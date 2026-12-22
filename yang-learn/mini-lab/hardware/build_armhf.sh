# usage: armhf.sh SRC OUT [JOBS]
set -e
F="-mcpu=cortex-a53 -mfpu=neon-fp-armv8 -mfloat-abi=hard -mfp16-format=ieee"
cmake -S "$1" -B "$2" -DCMAKE_SYSTEM_NAME=Linux -DCMAKE_SYSTEM_PROCESSOR=armv7l \
 -DCMAKE_C_COMPILER=${CROSS:-arm-linux-gnueabihf-}gcc -DCMAKE_CXX_COMPILER=${CROSS:-arm-linux-gnueabihf-}g++ \
 -DCMAKE_C_FLAGS="$F" -DCMAKE_CXX_FLAGS="$F" -DCMAKE_EXE_LINKER_FLAGS="-static" -DCMAKE_BUILD_TYPE=Release \
 -DBUILD_SHARED_LIBS=OFF -DGGML_NATIVE=OFF -DGGML_OPENMP=OFF -DLLAMA_CURL=OFF -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_TESTS=OFF -DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY
cmake --build "$2" -j "${3:-4}" --target llama-embedding llama-bench
