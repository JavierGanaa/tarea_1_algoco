#include <bits/stdc++.h>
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
typedef long long lld;
using namespace std::chrono;
namespace fs = std::filesystem;

lld** Strassen(lld** a, lld** b, int n, int l, int m);
lld** Naive(lld** a, lld** b, int n, int l, int m); 


long get_mem_usage(){         // extraído de https://www.youtube.com/watch?v=Os5cK0H8EOA
    struct rusage myusage;
    getrusage(RUSAGE_SELF, &myusage);
    return myusage.ru_maxrss;
}


int main(){

    string input_dir = "code/matrix_multiplication/data/matrix_input";
    string output_dir = "code/matrix_multiplication/data/matrix_output";
    string measurement_dir = "code/matrix_multiplication/data/measurements";


    for (const auto& entry : fs::directory_iterator(input_dir)){ // idea obtenida de https://www.geeksforgeeks.org/cpp/cpp-program-to-get-the-list-of-files-in-a-directory/

        string input_file = entry.path().string();
        string filename = entry.path().filename().string(); // da el nombre del archivo, sin el /code/...

        if((string)filename.substr(filename.size()-5, 1)=="2"){
            continue;
        }

        string input_name = filename.substr(0, filename.size()-6); // del nombre total del archivo le quita el _1.txt, dejando solo el nombre

        string output_file = output_dir + "/" + input_name + "_out.txt";
        string measurement_file = measurement_dir + "/" + input_name + "_mea.txt";

        ifstream in_f(input_file);
        if (!in_f.is_open()) {
            cerr << "No se pudo abrir " << input_file << "\n";
            continue;
        }

        //int n;

        string linea;
        getline(in_f, linea);

        // la cantidad de filas/columnas es igual a la cantidad de espacios en la primera línea + 1 (asumo que los txt siempre se generan con solo un espacio entre cada numero)
        int n = count(linea.begin(), linea.end(), ' ') + 1; 

        lld** mat1;
        mat1 = new lld*[n];
        for (int i = 0; i < n; i++){
            mat1[i] = new lld[n];
        }

        stringstream ss(linea);

        for(int i=0; i<n; i++){
            ss >> mat1[0][i];
        }
        for(int i=1; i<n; i++){
            getline(in_f, linea);
            stringstream ss(linea);
            for(int j=0; j<n; j++){
                ss >> mat1[i][j];
            }
        }

        string input_file_2 = input_dir + "/" + input_name + "_2.txt";

        ifstream in_f_2(input_file_2);
        if (!in_f_2.is_open()) {
            cerr << "No se pudo abrir " << input_file_2 << "\n";
            continue;
        }

        //string linea;
        getline(in_f_2, linea);

        // la cantidad de filas/columnas es igual a la cantidad de espacios en la primera línea + 1 (asumo que los txt siempre se generan con solo un espacio entre cada numero)
        //int n = count(linea.begin(), linea.end(), ' ') + 1; 

        lld** mat2;
        mat2 = new lld*[n];
        for (int i = 0; i < n; i++){
            mat2[i] = new lld[n];
        }

        ss.clear();
        ss.str(linea);

        for(int i=0; i<n; i++){
            ss >> mat2[0][i];
        }
        for(int i=1; i<n; i++){
            getline(in_f_2, linea);
            stringstream ss(linea);
            for(int j=0; j<n; j++){
                ss >> mat2[i][j];
            }
        }

        in_f.close();
        in_f_2.close();

        ofstream out_f(output_file);
        ofstream meas_f(measurement_file); 




        for(int i=0; i<2; i++){
            //size_t antes = memoria();
            auto inicio = high_resolution_clock::now();
            lld** matriz; // variable donde guardaremos la matriz resultado

            //vector<int> copia = numeros;

            long memoria_inicio = get_mem_usage();
            if(i==0){
                matriz = Strassen(mat1, mat2, n, n, n);
                //cout << "Quicksort" << "  " << copia[0] << ", " << copia[1] << ", " << copia[2] << ", " << copia[8] << ", " << copia[9] << "  " << input_name << "\n";
                cout << "ejecutando strassen\n";
                out_f << "Strassen -> \n";
            }   
            if(i==1){
                matriz = Naive(mat1, mat2, n, n, n);
                //cout << "Mergesort" << "\n";
                cout << "ejecutando naive\n";
                out_f << "\nNaive -> \n";
            }
            long memoria_fin = get_mem_usage();
            auto fin = high_resolution_clock::now();

            auto duracion = duration_cast<nanoseconds>(fin - inicio);
            double tiempo = duracion.count() / 1000; // ms
            long memoria_usada = memoria_fin - memoria_inicio;

            //if(i==0){
                for(int i=0; i<n; i++){
                    for(int j=0; j<n; j++){
                        out_f << matriz[i][j] << " ";  // pondremos el output solo con el algoritmo Strassen,
                    }                           // ya que basta con poner el output de uno de los algoritmos porque dan el mismo resultado
                    out_f << "\n";
                }
            //}    
            /*out_f << copia[0];
            for(int i=1; i<(int)copia.size(); i++){

                out_f << " " << copia[i];
            }
                */

            out_f << "\n";

            if(i==0){
                meas_f << "Strassen -> ";
            }
            if(i==1){
                meas_f << "Naive -> ";
            }
            
            meas_f << "Tiempo (ms): " << tiempo << " " << "\n";
            meas_f << "Memoria usada: " << memoria_usada << " " << "\n";
            //meas_f << "Delta memoria (KB): " << memoria_extra_usada << "\n";

            
        }    
        out_f.close();
        meas_f.close();



    }    





}



// en terminal wsl:
// make -C code/matrix_multiplication
// ./code/matrix_multiplication/matrix_multiplication























