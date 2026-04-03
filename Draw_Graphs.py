import matplotlib.pyplot as pyplot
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

def main():
    folder_names = ["Nucleos", "CUDA", "OpenCL", "Secuencial", "MPI", "OMP", "PThread"]

    #Cargar el archivo binario que contiene todos los datos en sorted_data
    with open("data.bin", "rb") as binary_file:
        sorted_data = pickle.load(binary_file)
    
    while True:
        try:
            print(  "+------------------------------------+\n"\
                    "| 1.Comparar tiempos de un algoritmo |\n"\
                    "| 5.Salir                            |\n"\
                    "+------------------------------------+" )
            opc = int(input())
            if (opc == 1):
                while True:
                    print(  "+------------+\n"\
                            "| 1.PC1      |\n"\
                            "| 2.PC2      |\n"\
                            "| 3.PC3      |\n"\
                            "| 4.PC4      |\n"\
                            "| 5.Regresar |\n"\
                            "+------------+" )
                    pc_opc = int(input())
                    for p in sorted_data.pc_list:    
                        if (p.name == "PC"+str(pc_opc)):
                            print(  "+--------------+\n"\
                                    "| 1.Nucleos    |\n"\
                                    "| 2.CUDA       |\n"\
                                    "| 3.OpenCL     |\n"\
                                    "| 4.Secuencial |\n"\
                                    "+--------------+" )
                            algrtm_opc = int(input())
                            if (algrtm_opc == 1):
                                files_list = []
                                print("Numero de nucleos")
                                cores_opc = int(input())
                                print(  "+-----------+\n"\
                                        "| 1.MPI     |\n"\
                                        "| 2.OMP     |\n"\
                                        "| 3.PThread |\n"\
                                        "+-----------+" )
                                algrtm_opc_2 = int(input())
                                if (cores_opc == 4):
                                    if (algrtm_opc_2 == 1):
                                        files_list = p.cores_4.mpi
                                    elif (algrtm_opc_2 == 2):
                                        files_list = p.cores_4.omp
                                    elif (algrtm_opc_2 == 3):
                                        files_list = p.cores_4.pthread
                                elif (cores_opc == 8):
                                    if (algrtm_opc_2 == 1):
                                        files_list = p.cores_8.mpi
                                    elif (algrtm_opc_2 == 2):
                                        files_list = p.cores_8.omp
                                    elif (algrtm_opc_2 == 3):
                                        files_list = p.cores_8.pthread 
                                elif (cores_opc == 10):
                                    if (algrtm_opc_2 == 1):
                                        files_list = p.cores_10.mpi
                                    elif (algrtm_opc_2 == 2):
                                        files_list = p.cores_10.omp
                                    elif (algrtm_opc_2 == 3):
                                        files_list = p.cores_10.pthread 
                                elif (cores_opc == 12):
                                    if (algrtm_opc_2 == 1):
                                        files_list = p.cores_12.mpi
                                    elif (algrtm_opc_2 == 2):
                                        files_list = p.cores_12.omp
                                    elif (algrtm_opc_2 == 3):
                                        files_list = p.cores_12.pthread    
                            elif (algrtm_opc == 2):
                                files_list = p.cuda
                            elif (algrtm_opc == 3):
                                files_list = p.opencl
                            elif (algrtm_opc == 4):
                                files_list = p.seq
                                for f in files_list:
                                    print(f)
                            graph_name = "PC"+str(pc_opc)
                            if (algrtm_opc == 1):
                                graph_name += " "+str(cores_opc)+" "+folder_names[algrtm_opc-1]+" "+folder_names[algrtm_opc_2+3]
                            else:
                                graph_name += " "+folder_names[algrtm_opc-1]
                            for f in files_list:
                                pyplot.plot(range(len(f.times_list)), f.times_list, marker = 'o', markersize=5, label = f.threads_num)
                                pyplot.xticks(range(len(f.mtxsize_list)),f.mtxsize_list)
                                pyplot.xlabel("Tamaño de matriz (n)")
                                pyplot.ylabel("Tiempo (s)")
                                pyplot.title(graph_name)
                                pyplot.legend()
                            pyplot.grid(True)

                            graph_name = graph_name.replace(" ", "_").lower()
                            pyplot.savefig("Graphs/"+graph_name+".png", dpi=300, bbox_inches='tight')
                            pyplot.show()
                    if (pc_opc == 5):
                        opc = 1
                        break
        
            if (opc == 5):
                break
        except ValueError:
            print("Valor Invalido")



    

    #Crear archivo .png de grafica
    #pyplot.savefig("grafica.png", dpi=300, bbox_inches='tight') 
    #os.system("grafica.png")

if __name__=="__main__":
    main()

""" 
grid_index = 1
for f in files_list:
    pyplot.subplot(3,3,grid_index)
    pyplot.plot(range(len(f.times_list)), f.times_list, marker = 'o', label = f.threads_num)
    pyplot.xticks(range(len(p.cores_4.mpi[0].mtxsize_list)),p.cores_4.mpi[0].mtxsize_list)
    pyplot.xlabel("Tamaño de matriz (n)")
    pyplot.ylabel("Tiempo (s)")
    pyplot.title(f.threads_num)
    pyplot.legend()
    grid_index += 1
pyplot.show()
"""