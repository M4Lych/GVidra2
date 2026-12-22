cmake_minimum_required(VERSION 3.22)

project(GVidra VERSION 0.1.0 LANGUAGES CXX)

if(NOT ANDROID)
    message(FATAL_ERROR
        "GVidra is an Android native mod. Configure with the Android NDK toolchain.")
endif()

if(NOT ANDROID_ABI STREQUAL "arm64-v8a")
    message(FATAL_ERROR "GVidra currently supports only arm64-v8a; got '${ANDROID_ABI}'.")
endif()

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# The Preloader 0.2.3 source is downloaded only to consume its public headers.
# We deliberately do not add its runtime target or redistribute its binaries.
set(PRELOADER_ANDROID_ROOT "" CACHE PATH "Existing Preloader Android SDK checkout (optional)")
set(_gvidra_deps_dir "${CMAKE_BINARY_DIR}/_gvidra_deps")
file(MAKE_DIRECTORY "${_gvidra_deps_dir}")

if(PRELOADER_ANDROID_ROOT)
    set(_preloader_root "${PRELOADER_ANDROID_ROOT}")
else()
    set(_preloader_archive "${_gvidra_deps_dir}/preloader-android-0.2.3.tar.gz")
    set(_preloader_extract "${_gvidra_deps_dir}/preloader-android-0.2.3")
    if(NOT EXISTS "${_preloader_extract}/include/pl/Mod.hpp")
        file(DOWNLOAD
            "https://github.com/LiteLDev/preloader-android/archive/refs/tags/0.2.3.tar.gz"
            "${_preloader_archive}"
            EXPECTED_HASH SHA256=1794d67defd98c583e09ea738af1476082a3a4d76cc9e85c5eab3843e3a88f7f
            TLS_VERIFY ON
            STATUS _preloader_download_status
        )
        list(GET _preloader_download_status 0 _preloader_download_code)
        if(NOT _preloader_download_code EQUAL 0)
            list(GET _preloader_download_status 1 _preloader_download_message)
            message(FATAL_ERROR "Could not download pinned Preloader SDK 0.2.3: ${_preloader_download_message}")
        endif()
        file(MAKE_DIRECTORY "${_preloader_extract}")
        file(ARCHIVE_EXTRACT INPUT "${_preloader_archive}" DESTINATION "${_preloader_extract}")
        file(GLOB _preloader_extracted_roots LIST_DIRECTORIES true
            "${_preloader_extract}/preloader-android-0.2.3*")
        if(_preloader_extracted_roots)
            list(GET _preloader_extracted_roots 0 _preloader_root)
        else()
            message(FATAL_ERROR "Preloader archive extracted, but its expected source directory was not found.")
        endif()
    endif()
endif()

if(NOT EXISTS "${_preloader_root}/include/pl/Mod.hpp")
    message(FATAL_ERROR "PRELOADER_ANDROID_ROOT must contain include/pl/Mod.hpp")
endif()

# Preloader's public Logger.hpp includes fmt headers. GVidra uses Android's
# native logger directly, so these headers are needed for compilation only.
include(FetchContent)
FetchContent_Declare(
    fmt_headers
    GIT_REPOSITORY https://github.com/fmtlib/fmt.git
    GIT_TAG 11.2.0
    GIT_SHALLOW TRUE
)
FetchContent_GetProperties(fmt_headers)
if(NOT fmt_headers_POPULATED)
    FetchContent_Populate(fmt_headers)
endif()
if(NOT EXISTS "${fmt_headers_SOURCE_DIR}/include/fmt/format.h")
    message(FATAL_ERROR "Could not locate fmt 11.2.0 public headers.")
endif()

find_library(ANDROID_LOG_LIBRARY log REQUIRED)

add_library(GVidra SHARED
    src/GVidra.cpp
)

set_target_properties(GVidra PROPERTIES
    OUTPUT_NAME "GVidra"
    CXX_VISIBILITY_PRESET hidden
    VISIBILITY_INLINES_HIDDEN YES
    LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/out/${ANDROID_ABI}"
)

target_include_directories(GVidra PRIVATE
    "${_preloader_root}/include"
    "${fmt_headers_SOURCE_DIR}/include"
)

target_compile_definitions(GVidra PRIVATE
    GVIDRA_VERSION="${PROJECT_VERSION}"
    GVIDRA_RENDERER_ENABLED=0
)

target_compile_options(GVidra PRIVATE
    -Wall
    -Wextra
    -Wpedantic
    -Wconversion
    -Wsign-conversion
)

target_link_libraries(GVidra PRIVATE "${ANDROID_LOG_LIBRARY}")

message(STATUS "GVidra version: ${PROJECT_VERSION}")
message(STATUS "GVidra ABI: ${ANDROID_ABI}")
message(STATUS "GVidra Android API: ${ANDROID_PLATFORM}")
message(STATUS "Preloader SDK: public headers 0.2.3 (not linked or bundled)")
message(STATUS "GVidra renderer integration: DISABLED (no verified MCBE 1.26.70 render callback yet)")
