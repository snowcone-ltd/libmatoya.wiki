`libmatoya` changes frequently and is not intended to be distributed as a shared library. It will never use wrapped build systems like CMake, Visual Studio projects, or Automake. `libmatoya` ships with simple makefiles that output lean static libraries. The only public header you are required to include is [`matoya.h`](/matoya/libmatoya/blob/master/src/matoya.h).

#### Windows
```shell
nmake
```
#### macOS / Linux
```shell
make
```

#### iOS / tvOS
```shell
# Device
make TARGET=iphoneos ARCH=arm64
make TARGET=appletvos ARCH=arm64

# Simulator
make TARGET=iphonesimulator
make TARGET=appletvsimulator
```
#### Web
```shell
# Must be built on a Unix environment, see the GNUmakefile for details
make WASM=1
```
#### Android
```shell
# Must be built on a Unix environment, see the GNUmakefile for details
make android
```

### Dependencies

A major goal of `libmatoya` is to avoid third-party dependencies and wrap system dependencies wherever possible. This approach keeps `libmatoya` very small while relying on performant and well-tested libraries shipped with the target platforms. Required system libraries are guaranteed to be present per [Platform Support](/matoya/libmatoya#platform-support). Third-party dependencies are compiled with `libmatoya` from the [`/deps`](/matoya/libmatoya/blob/master/deps) directory.

| Library                                                     | License | Role                                              |
| ----------------------------------------------------------- | ------- | ------------------------------------------------- |
| [`cJSON`](https://github.com/DaveGamble/cJSON)              | MIT     | JSON support                                      |
| [`OpenGL`](https://github.com/KhronosGroup/OpenGL-Registry) | MIT     | OpenGL and OpenGLES headers                       |
| [`miniz`](https://github.com/richgel999/miniz)              | MIT     | Decompression for HTTP requests                   |
| [`stb`](https://github.com/nothings/stb)                    | MIT     | Image compression/decompression on Unix platforms |

On Linux, you are required only to link against the C standard library. All other dependencies are queried at run time with `dlopen`. These "system" dependencies all have a long history of ABI stability and wide package manager support on the major distros.

- `libX11.so.6`
    - `libXi.so.6`
	- `libXcursor.so.1`
- `libGL.so.1`
- `libasound.so.2`
- `libudev.so.1`
- `libcrypto.so.1.1 OR libcrypto.so.1.0.0`
- `libssl.so.1.1 OR libssl.so.1.0.0`
