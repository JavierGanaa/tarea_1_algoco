# Variables del compilador
CXX = g++
CXXFLAGS = -Wall -std=c++17

# Nombre del archivo ejecutable final
TARGET = matrix_multiplication

# Encuentra todos los archivos .cpp (sorting.cpp y los de la carpeta algorithms)
SRCS = matrix_multiplication.cpp $(wildcard algorithms/*.cpp)

# Convierte los nombres de .cpp a .o (archivos objeto)
OBJS = $(SRCS:.cpp=.o)

# Regla principal para compilar el programa
$(TARGET): $(OBJS)
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(OBJS)

# Regla para compilar cada archivo .cpp en un archivo objeto .o
%.o: %.cpp
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Regla para limpiar los archivos compilados
clean:
	rm -f $(OBJS) $(TARGET)