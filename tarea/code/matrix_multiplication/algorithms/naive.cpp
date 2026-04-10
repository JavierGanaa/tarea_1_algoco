// código extraido de https://www.geeksforgeeks.org/dsa/strassens-matrix-multiplication-algorithm-implementation/


// Multiplication Algorithm
#include <bits/stdc++.h>
using namespace std;
typedef long long lld;


//inline 
lld** Naive(lld** a, lld** b, int n,     // este código fue extraído de la misma página
                                    int l, int m)        // que el código de Strassen, solo le cambié el nombre (originalmente era MatrixMultiply), 
{                                                        // esta función es la implementación Naive de multiplicación de matrices,
    lld** c = new lld*[n];                               // en el programa de Strassen este código es para los casos de matriz tamaño 1.
    for (int i = 0; i < n; i++)
        c[i] = new lld[m];

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            c[i][j] = 0;
            for (int k = 0; k < l; k++) {
                c[i][j] += a[i][k] * b[k][j];
            }
        }
    }
    return c;
}


