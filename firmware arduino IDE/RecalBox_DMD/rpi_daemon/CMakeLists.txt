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

# --- affichage ---------------------------------------------------------------
add_library(dmd_display STATIC
  src/display/display.cpp
  src/display/backend_png.cpp)
target_include_directories(dmd_display PUBLIC src/display)

# --- coeur (config, caches, medias, moteur) ------------------------------------
add_library(dmd_core STATIC
  src/core/sdfs.cpp
  src/core/config.cpp
  src/core/engine.cpp
  src/media/syscache.cpp
  src/media/gamescache.cpp
  src/media/pack.cpp
  src/media/stdgif.cpp
  src/media/pngdecode.cpp
  src/media/playlist.cpp
  src/ui/score.cpp
  src/net/udpserver.cpp)
target_include_directories(dmd_core PUBLIC src/core src/media src/net src/ui)
target_link_libraries(dmd_core PUBLIC dmd_display gif png pthread atomic)  # atomic : std::atomic<uint64_t> sur ARM 32 bits

# --- outils ------------------------------------------------------------------
add_executable(dmd_show tools/dmd_show.cpp)
target_link_libraries(dmd_show dmd_display)

add_executable(dmd_play tools/dmd_play.cpp)
target_link_libraries(dmd_play dmd_core)

add_executable(dmd_daemon src/main.cpp)
target_link_libraries(dmd_daemon dmd_core)

if(WITH_HZELLER)
  add_library(dmd_hzeller STATIC src/display/backend_hzeller.cpp src/display/sched_tune.cpp)
  target_include_directories(dmd_hzeller PUBLIC src/display src/core)
  # SYSTEM : masque les avertissements des en-tetes de hzeller, qui ne sont pas les notres
  target_include_directories(dmd_hzeller SYSTEM PUBLIC ${RGBMATRIX_DIR}/include)
  target_link_libraries(dmd_hzeller PUBLIC dmd_display
    ${RGBMATRIX_DIR}/lib/librgbmatrix.a rt m pthread)
  foreach(t dmd_show dmd_play dmd_daemon)
    target_compile_definitions(${t} PRIVATE WITH_HZELLER)
    target_link_libraries(${t} dmd_hzeller)
  endforeach()
endif()
