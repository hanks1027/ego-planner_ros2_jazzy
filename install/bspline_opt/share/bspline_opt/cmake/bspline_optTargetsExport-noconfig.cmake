#----------------------------------------------------------------
# Generated CMake target import file.
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "bspline_opt::bspline_opt" for configuration ""
set_property(TARGET bspline_opt::bspline_opt APPEND PROPERTY IMPORTED_CONFIGURATIONS NOCONFIG)
set_target_properties(bspline_opt::bspline_opt PROPERTIES
  IMPORTED_LOCATION_NOCONFIG "${_IMPORT_PREFIX}/lib/libbspline_opt.so"
  IMPORTED_SONAME_NOCONFIG "libbspline_opt.so"
  )

list(APPEND _cmake_import_check_targets bspline_opt::bspline_opt )
list(APPEND _cmake_import_check_files_for_bspline_opt::bspline_opt "${_IMPORT_PREFIX}/lib/libbspline_opt.so" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
