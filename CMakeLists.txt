cmake_minimum_required(VERSION 3.8)
project(ika_montaj)

# ROS 2 için gerekli paketleri bul
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_COMPILER_IS_CLANG)
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Klasörleri install et (meshes, urdf, launch, config)
install(DIRECTORY
  config
  launch
  meshes
  urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
