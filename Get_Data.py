from pathlib import Path
import pickle
import os

class File:
    def __init__(self, mtxsize_list, threads_num, times_list):
        self.mtxsize_list = mtxsize_list
        self.threads_num = threads_num
        self.times_list = times_list
    
    def __str__(self):
        output = ""
        for i in range(0,len(self.mtxsize_list),1):
            output += str(self.mtxsize_list[i]) + " " + str(self.threads_num) + " " + str(self.times_list[i]) + "\n"
        return output
        
class Algorithm:
    def __init__(self):
        self.mpi = [] # Arreglo de tipo File
        self.omp = [] # Arreglo de tipo File
        self.pthread = [] # Arreglo de tipo File
    
    def __str__(self):
        output = ""
        output +="---------MPI---------\n"
        for f in self.mpi:
            output += str(f) + "\n"
        output +="---------OMP---------\n"
        for f in self.omp:
            output += str(f) + "\n"
        output +="-------PTHREAD-------\n"
        for f in self.pthread:
            output += str(f) + "\n"
        return output
class PC:
    def __init__(self,name):
        self.name = name
        self.cores_4 = Algorithm()
        self.cores_8 = Algorithm()
        self.cores_10 = Algorithm()
        self.cores_12 = Algorithm()
        self.cuda = [] # Arreglo de tipo File
        self.opencl = [] # Arreglo de tipo File
        self.seq = [] # Arreglo de tipo File

    def __str__(self):
        output = ""
        output +="**********"+self.name+"********\n"
        output +="--------4_CORES------\n"
        output += str(self.cores_4)
        output +="--------8_CORES------\n"
        output += str(self.cores_8)
        output +="-------10_CORES------\n"
        output += str(self.cores_10)
        output +="-------12_CORES------\n"
        output += str(self.cores_12)
        output +="---------CUDA--------\n"
        for f in self.cuda:
            output += str(f) + "\n"
        output +="--------OPENCL-------\n"
        for f in self.opencl:
            output += str(f) + "\n"
        output +="---------SEQ---------\n"
        for f in self.seq:
            output += str(f) + "\n"
        return output

class SortedData:
    def __init__(self):
        self.pc_list = []

# Obtiene el valor real de tiempos que tiene el archivo de texto
def get_data_from_text(file_path):
    
    with open(file_path) as f:
        threads_obtained = False
        mtxsize_list = []
        times_list = []
        # Iterador para poder saltar la primera linea que actua como cabezera
        line_iter = iter(f)
        next(line_iter)
        # Cuando no hay mas elementos en el iterador se lanza la excepcion StopIteration y se termina el ciclo  
        while True:
            try:
                current_line = next(line_iter)
                # Valor al que corresponde el numero siendo evaluado
                num_type = 1
                # Indice del caracter actual
                char_index = 0
                # String que contiene el numero siendo evaluado
                chars_to_num= ""
                # Se recorre la linea separando los valores numericos
                for c in current_line:
                    if (c == ' ' or char_index == len(current_line)-1):
                        # Si es el utimo caracter se agrega ese caracter a el string que contiene el numero
                        if(char_index == len(current_line)-1):
                            chars_to_num += c
                        #Se evalua a que valor corresponde ese numero
                        if (num_type == 1):
                            mtxsize_list.append (int(chars_to_num))
                            chars_to_num= ""
                        elif (num_type == 2):
                            if (not(threads_obtained)):
                                threads_num = int(chars_to_num)
                                threads_obtained = True
                            chars_to_num= ""
                        elif (num_type == 3):
                            times_list.append(float(chars_to_num))
                        num_type += 1   
                    else:
                        # Se suman los caracteres para construir un string que contenga el numero
                        chars_to_num += c
                    char_index += 1
            except StopIteration:
                break
        #Devuelve arreglo de tipo RowData que contiene los datos de cada linea del archivo de texto
        return File(mtxsize_list, threads_num, times_list)

def sort_data(pc, folders_path, file_data):
    if (folders_path[1][-5:] == "CORES"):
        if(folders_path[1][:2] == "4_"):
            if(folders_path[2] == "MPI"):
                pc.cores_4.mpi.append(file_data)
            elif(folders_path[2] == "OMP"):
                pc.cores_4.omp.append(file_data)
            elif(folders_path[2] == "PThread"):
                pc.cores_4.pthread.append(file_data)
        elif(folders_path[1][:2] == "8_"):
            if(folders_path[2] == "MPI"):
                pc.cores_8.mpi.append(file_data)
            elif(folders_path[2] == "OMP"):
                pc.cores_8.omp.append(file_data)
            elif(folders_path[2] == "PThread"):
                pc.cores_8.pthread.append(file_data)
        elif(folders_path[1][:3] == "10_"):
            if(folders_path[2] == "MPI"):
                pc.cores_10.mpi.append(file_data)
            elif(folders_path[2] == "OMP"):
                pc.cores_10.omp.append(file_data)
            elif(folders_path[2] == "PThread"):
                pc.cores_10.pthread.append(file_data)
        elif(folders_path[1][:3] == "12_"):
            if(folders_path[2] == "MPI"):
                pc.cores_12.mpi.append(file_data)
            elif(folders_path[2] == "OMP"):
                pc.cores_12.omp.append(file_data)
            elif(folders_path[2] == "PThread"):
                pc.cores_12.pthread.append(file_data)
    elif (folders_path[1] == "CUDA"):
        pc.cuda.append(file_data)
    elif (folders_path[1] == "OpenCL"):
        pc.opencl.append(file_data) 
    elif (folders_path[1] == "Seq"):
        pc.seq.append(file_data)  
    return pc

def process_text_files(search_root):
    sorted_data = SortedData()
    # Recorre todos los archivos
    # roots contiene el path desde el origen hasta la carpeta donde se esta evaluando actualmente
    # dirs contiene las carpetas que se encuentran en donde se esta evaluando actualmente
    # files contiene los archivos en donde se esta evaluando actualmente
    for root, dirs, files in os.walk(search_root):
        if "Ignore_Content" in dirs:
            dirs.remove("Ignore_Content")
        for file_name in files:
            # Al encontrar un archivo de texto lo procesa para obtener los tiempos
            if file_name.endswith(".txt"):
                folders = Path(root).parts
                for i in range (0,len(folders),1):
                    # Verificamos que hay una carpeta llamada PC_
                    if (folders[i][:2] == "PC"):
                        current_file = get_data_from_text(root+'\\'+file_name)
                        if len(sorted_data.pc_list) != 0:
                            pc_exists = False
                            for pc in sorted_data.pc_list:
                                
                                if (pc.name == folders[i]):
                                    pc_exists = True
                                    pc = sort_data(pc, folders[i:], current_file)
                            if (not pc_exists):
                                sorted_data.pc_list.append(sort_data(PC(folders[i]), folders[i:], current_file))
                        else:
                            sorted_data.pc_list.append(sort_data(PC(folders[i]), folders[i:], current_file))
                        break                    
    return sorted_data
           
def main():
    # Obtener objeto tipo SortedData
    sorted_data = process_text_files(".")
    # Pasar datos a un archivo binario
    with open("data.bin","wb") as binary_file:
        pickle.dump(sorted_data, binary_file)
    
    # Imprimir todos los datos para verificaciones
    #print(sorted_data.pc_list[0])
    

if __name__ == "__main__":
    main()

