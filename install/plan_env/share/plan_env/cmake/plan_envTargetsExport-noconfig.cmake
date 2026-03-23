#----------------------------------------------------------------
# Generated CMake target import file.
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "plan_env::plan_env" for configuration ""
set_property(TARGET plan_env::plan_env APPEND PROPERTY IMPORTED_CONFIGURATIONS NOCONFIG)
set_target_properties(plan_env::plan_env PROPERTIES
  IMPORTED_LOCATION_NOCONFIG "${_IMPORT_PREFIX}/lib/libplan_env.so"
  IMPORTED_SONAME_NOCONFIG "libplan_env.so"
  )

list(APPEND _cmake_import_check_targets plan_env::plan_env )
list(APPEND _cmake_import_check_files_for_plan_env::plan_env "${_IMPORT_PREFIX}/lib/libplan_env.so" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
