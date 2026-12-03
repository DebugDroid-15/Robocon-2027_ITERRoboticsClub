cmake_minimum_required(VERSION 3.16)
project(mustika_arena)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config models worlds launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
