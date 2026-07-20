cmake_minimum_required(VERSION 3.8)
project(cafe_robot_simulation)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic -std=c++17)
endif()

find_package(ament_cmake REQUIRED)

# Oluşturduğumuz klasörleri install/ dizinine kopyalar
install(DIRECTORY
  launch
  urdf
  worlds
  rviz
  maps
  params
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
