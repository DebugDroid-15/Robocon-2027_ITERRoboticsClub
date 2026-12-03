cmake_minimum_required(VERSION 3.16)
project(mustika_physics)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config worlds launch scenarios
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
