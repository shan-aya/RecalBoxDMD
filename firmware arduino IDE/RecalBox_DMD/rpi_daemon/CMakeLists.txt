cmake_minimum_required(VERSION 3.13)
project(dmd_rpi CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()
add_compile_options(-Wall -Wextra)

# Pilote des dalles : rpi-rgb-led-matrix (hzeller, GPL 2.0+), compile a part sur le Pi (make -C lib).
option(WITH_HZELLER "Sortie sur les dalles via rpi-rgb-led-matrix" ON)
set(RGBMATRIX_DIR "$ENV{HOME}/rpi-rgb-led-matrix" CACHE PATH "Dossier de rpi-rgb-led-matrix")

add_library(dmd_display STATIC
  src/display/display.cpp
  src/display/backend_png.cpp)
target_include_directories(dmd_display PUBLIC src/display)

add_executable(dmd_show tools/dmd_show.cpp)
target_link_libraries(dmd_show dmd_display)

if(WITH_HZELLER)
  add_library(dmd_hzeller STATIC src/display/backend_hzeller.cpp)
  target_include_directories(dmd_hzeller PUBLIC src/display)
  # SYSTEM : masque les avertissements des en-tetes de hzeller, qui ne sont pas les notres
  target_include_directories(dmd_hzeller SYSTEM PUBLIC ${RGBMATRIX_DIR}/include)
  target_link_libraries(dmd_hzeller PUBLIC dmd_display
    ${RGBMATRIX_DIR}/lib/librgbmatrix.a rt m pthread)
  target_compile_definitions(dmd_show PRIVATE WITH_HZELLER)
  target_link_libraries(dmd_show dmd_hzeller)
endif()
