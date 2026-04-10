#include <iostream>
#include <algorithm>
#include <vector>
#include <chrono>
#include <fstream>
#include <string>
#include <sys/stat.h>
#include <fstream>
#include <filesystem>
#include <sys/resource.h>


using namespace std;
using namespace std::chrono;
namespace fs = std::filesystem;



void mergesort(vector<int>& vec, int left, int right);
void quicksort(int arr[], int left, int right);
vector<int> sortArray(vector<int>& arr);


long get_mem_usage(){         // extraído de https://www.youtube.com/watch?v=Os5cK0H8EOA
    struct rusage myusage;
    getrusage(RUSAGE_SELF, &myusage);
    return myusage.ru_maxrss;
}


int main(){

    string input_dir = "code/sorting/data/array_input";
    string output_dir = "code/sorting/data/array_output";
    string measurement_dir = "code/sorting/data/measurements";


    for (const auto& entry : fs::directory_iterator(input_dir)){ // idea obtenida de https://www.geeksforgeeks.org/cpp/cpp-program-to-get-the-list-of-files-in-a-directory/

        string input_file = entry.path().string();
        string filename = entry.path().filename().string(); // da el nombre del archivo, sin el /code/...

        string input_name = filename.substr(0, filename.size()-4); // del nombre total del archivo le quita el .txt, dejando solo el nombre

        string output_file = output_dir + "/" + input_name + "_out.txt";
        string measurement_file = measurement_dir + "/" + input_name + "_mea.txt";

        ifstream in_f(input_file);
        if (!in_f.is_open()) {
            cerr << "No se pudo abrir " << input_file << "\n";
            continue;
        }

        vector<int> numeros; // idea y código extraída de https://stackoverflow.com/questions/53704212/reading-line-of-integers-directly-into-vector
        int num;
        while (in_f >> num) {
            numeros.push_back(num);
        }
        in_f.close();

        ofstream out_f(output_file);
        ofstream meas_f(measurement_file); 

        for(int i=0; i<3; i++){
            //size_t antes = memoria();
            auto inicio = high_resolution_clock::now();

            vector<int> copia = numeros;

            long memoria_inicio = get_mem_usage();
            if(i==0){
                quicksort(copia.data(), 0, (int)copia.size()-1);
                cout << "Quicksort" << "  " << copia[0] << ", " << copia[1] << ", " << copia[2] << ", " << copia[8] << ", " << copia[9] << "  " << input_name << "\n";
                out_f << "QuickSort -> ";
            }   
            if(i==1){
                mergesort(copia, 0, (int)copia.size()-1);
                cout << "Mergesort" << "\n";
                out_f << "MergeSort -> ";
            }
            if(i==2){
                sortArray(copia);
                cout << "Sort" << "\n";
                out_f << "Sort -> ";
            }
            long memoria_fin = get_mem_usage();
            auto fin = high_resolution_clock::now();

            auto duracion = duration_cast<nanoseconds>(fin - inicio);
            double tiempo = duracion.count() / 1000; // ms
            long memoria_usada = memoria_fin - memoria_inicio;

            out_f << copia[0];
            for(int i=1; i<(int)copia.size(); i++){

                out_f << " " << copia[i];
            }

            out_f << "\n";

            if(i==0){
                meas_f << "QuickSort -> ";
            }
            if(i==1){
                meas_f << "MergeSort -> ";
            }
            if(i==2){
                meas_f << "Sort -> ";
            }
            
            meas_f << "Tiempo (ms): " << tiempo << " " << "\n";
            meas_f << "Memoria usada: " << memoria_usada << " " << "\n";
            //meas_f << "Delta memoria (KB): " << memoria_extra_usada << "\n";

            
        }    
        out_f.close();
        meas_f.close();


    }

    return 0;



}



// en terminal wsl:
// make -C code/sorting
// ./code/sorting/sorting





