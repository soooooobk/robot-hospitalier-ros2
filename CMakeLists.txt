cmake_minimum_required(VERSION 3.8)
project(mon_robot)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

# Installe les dossiers
install(DIRECTORY urdf launch worlds config
  DESTINATION share/${PROJECT_NAME}
)
install(PROGRAMS
  mon_robot/hospital_robot_node.py
  mon_robot/walk_node.py
  mon_robot/walk_gz_node.py
  DESTINATION lib/${PROJECT_NAME}
)
)


ament_package()

