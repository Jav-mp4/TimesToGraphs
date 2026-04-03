#include <fstream>
#include <iostream>
#include <filesystem>
#include <string>
#include <vector>
#include <cmath>
#include <cstdlib>

class DataLine {
public:
    int matrix_size;
    int threads;
    double time;
    DataLine (){
        this->matrix_size = 0;
        this->threads = 0;
        this->time = 0;
    }

    DataLine (int matrix_size, int threads, double time){
        this->matrix_size = matrix_size;
        this->threads = threads;
        this->time = time;
    }

    void toString() {
        std::cout<<"|" + std::to_string(matrix_size) + "|" + std::to_string(threads) + "|";
        std::cout<<std::fixed<<std::setprecision(10)<<time;
        std::cout<<"|"<<std::endl;

    }
};

class DataFile {
public:
    std::vector <std::string> file_path;
    std::string file_name;
    std::vector <DataLine> data_lines;

    void toString() {
        for (int i = 0; i<file_path.size() ;i++){
            std::cout<<"\\"<<file_path[i];
        }std::cout<<"\n";
        std::cout<<file_name<<std::endl;
        for (DataLine l : data_lines) {
            l.toString();
        }
    }

    void path_ToString () {
        for (int i = 0; i<file_path.size() ;i++){
            std::cout<<"\\"<<file_path[i];
        }std::cout<<"\\"<<data_lines[0].threads<<"\n";
    }
};

class DataBatch {
public:
    std::vector <DataFile> data_files;

    void toString() {
        for (DataFile f : data_files) {
            f.toString();
        }
    }
};

double exponent_to_double(std::string number_string) {
    for (int i=number_string.size()-1 ; i>-1 ; i--) {
        if (number_string.at(i) == 'e') {
            int exponent, sign = 1;
            std::string temp_s = "";
            //Asigna el numero que se encuentra antes de encontrar el caracter 'e' como base
            double base = stod(number_string.substr(0, i));
            i++;
            //Si tiene signo negativo se le asigna a sign
            if (number_string.at(i) == '-') {
                sign = -1;
                i++;
            }
            while(i < number_string.size()){
                temp_s+=number_string.at(i);
                i++;
            }
            exponent = std::stod(temp_s) * sign;
            //Regresa numero real
            return base * pow(10, exponent);;
        }
    }
    //Si no encuentra exponente devuelve el numero convertido a double son stod
    return std::stod(number_string);
}

std::vector <std::string> create_file_path(std::filesystem::path current_folder, std::vector <std::string>folder_paths) {
    //Checa que el folder actual no sea la raiz y si no lo es lo agrega a folder_paths
    if (current_folder.filename().string()!=".") {
        folder_paths=create_file_path (current_folder.parent_path(),folder_paths);
        folder_paths.resize(folder_paths.size()+1,current_folder.filename().string());
    }
    return folder_paths;
}

double average_rate_of_change(std::vector <double>values) {
    double mean = 0;
    int i;
    for(i = 1 ; i<values.size() ; i++) {
        mean+= values[i] - values[i-1];
    }
    return mean / values.size()-1;
}

//Obtiene promedio del cambio entre tiempos
DataFile txt_to_DataFile(std::filesystem::directory_entry file_path) {
    std::ifstream active_file(file_path.path().string());
    std::string string_line, string_value="";
    DataFile current_data_file;
    DataLine current_data_line;
    int char_index, value_type, i = -1;
    bool is_evaluating;

    //Saltar cabezera
    getline(active_file, string_line);
    //Intenta abrir el archivo de texto
    if (active_file.is_open()) {
        //Recorre el archivo de texto linea por linea y las va asignando a un string
        while (getline(active_file, string_line)) {
            //Agregar un data_line a el vector
            current_data_file.data_lines.resize(current_data_file.data_lines.size()+1);
            i++;
            //Se restablecen las variables usadas para recorrer la linea de texto
            is_evaluating = false;
            value_type = 0;
            char_index = 0;
            for (char c : string_line){
                //Si encuentra un espacio vacio o si se llega al ultimo caracter se procesa el valor y se cambia is_evaluating para esperar a encontrar otro valor 
                if(c == ' ' || char_index == string_line.size()-1){
                    if(c != ' '){
                        string_value += c;
                    }
                    is_evaluating = false;
                    switch (value_type) {
                        case 1: {
                            current_data_line.matrix_size = std::stoi(string_value);
                            string_value = "";
                        }break;

                         case 2: {
                            current_data_line.threads = std::stoi(string_value);
                            string_value = "";
                        }break;

                         case 3: {
                            current_data_line.time = exponent_to_double(string_value);
                            string_value = "";
                        }break;
                    }
                }else{
                    //Si no esta evaluando un numero cambia la bandera para mostrar que se esta evaluando y se asigna el numero de tipo de dato 
                    if (!is_evaluating){
                        value_type++;
                        is_evaluating = true;
                    }
                    string_value += c;
                }
                //Indice de caracter del string
                char_index++;
            }
            //Se agregan los valores convertidos de la linea de texto a el vector data_lines
            current_data_file.data_lines[i] = current_data_line;
        }
        active_file.close();
    }
    //Se asigna el camino del archivo y su nombre
    current_data_file.file_path.resize(0);
    current_data_file.file_name = file_path.path().filename().string();
    current_data_file.file_path = create_file_path(file_path.path().parent_path(),current_data_file.file_path);
    return current_data_file;
}

int main() {
    std::filesystem::directory_entry current_file;
    std::string temp_string, full_path;
    int i, list_size, hardware_type,algorithm_type;
    DataBatch batch;
    bool ignore = false;
    //------------------------------------LEER LOS .TXT Y EXTRAER SUS DATOS REALES-------------------------------------//
    //Recorre todos los archivos en la carpeta y subcarpetas donde se ejecutó el programa usando un iterador de directorio
    //Al objeto iterador se le agrega '*' para poder manejarlo como un std::filesystem::directory_entry
    for (std::filesystem::recursive_directory_iterator current_iterator = std::filesystem::recursive_directory_iterator("."); 
        current_iterator != std::filesystem::recursive_directory_iterator(); ++current_iterator) {
        
        current_file = *current_iterator;
        if (current_file.is_directory() && current_file.path().filename() == "Ignore_Content"){
            current_iterator.disable_recursion_pending();
        }
        
        //Entra al encontrar un archivo typo .txt
        if (current_file.path().extension() == ".txt" && !ignore) {
            //Obtener datos utiles del archivo de texto (direccion por carpetas, nombre del archivo y los datos numericos que contiene)
            batch.data_files.resize(batch.data_files.size()+1);
            batch.data_files[batch.data_files.size()-1] = txt_to_DataFile(current_file);      
        }
    }

    //------------------------------------OBTENER PROMEDIOS-------------------------------------//    
    for(DataFile f : batch.data_files) {
        std::vector <double> double_vector;
        double_vector.resize(0);
        for(i = 0 ; i<f.data_lines.size() ; i++) {
            double_vector.resize(double_vector.size()+1);
            double_vector[i] = f.data_lines[i].time;
        }
        f.path_ToString();
        std::cout<<average_rate_of_change(double_vector)<<std::endl;
    }

    



    //Imprimir todos los archivos
    //batch.toString();
}




/*
-------------------------------LEER-----------------------------------------------
std::ifstream active_file("texto_test_1.txt");
    std::string temp_string;

    if (active_file.is_open()) {
        while (getline(active_file, temp_string)) {
            std::cout << temp_string << std::endl;
        }
        active_file.close();
    }
    */


/*
------------------------------ESCRIBIR---------------------------------------------
std::ofstream active_file("texto_test_1.txt");

 if (active_file.is_open()) {
     active_file << "temp_string 1\n";
     active_file << 25 << "\n";
     active_file.close();
 }
*/

/*
-------------------------------BUSCAR active_file--------------------------------------------
Itera sobre todos los active_files en la folder_name actual: std::filesystem::directory_iterator
Itera sobre todos los active_files en la folder_name actual y sus subfolder_names: std::filesystem::recursive_directory_iterator
const: No se puede modificar el active_file
&: Referencia directa (no copia)
".": folder_name donde se ejecuta el programa
    for (const std::filesystem::directory_entry& entry : std::filesystem::recursive_directory_iterator(".")) {
        if (entry.path().extension() == ".txt") {
            std::cout << entry.path().string() << std::endl;
        }
    }
*/