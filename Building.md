`libmatoya` changes frequently and is not intended to be distributed as a shared library. It will never use wrapped build systems like CMake, Visual Studio projects, or Automake. `libmatoya` ships with simple makefiles that output lean static libraries. The only public header you are required to include is [`matoya.h`](/chrisd1100/libmatoya/blob/master/src/matoya.h).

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

A major goal of `libmatoya` is to avoid third-party dependencies and wrap system dependencies wherever possible. This approach keeps `libmatoya` very small while relying on performant and well-tested libraries shipped with the target platforms. Required system libraries are guaranteed to be present per [Platform Support](/chrisd1100/libmatoya#platform-support). Third-party dependencies are compiled with `libmatoya` from the [`/deps`](/chrisd1100/libmatoya/blob/master/deps) directory.

| Library                                                             | License    | Role                        |
| ------------------------------------------------------------------- | ---------- | --------------------------- |
| [`WebView2`](https://www.nuget.org/packages/Microsoft.Web.WebView2) | BSD        | Microsoft WebView2 headers  |
| [`OpenGL`](https://github.com/KhronosGroup/OpenGL-Registry)         | MIT        | OpenGL and OpenGLES headers |
| [`Vulkan`](https://github.com/KhronosGroup/Vulkan-Headers)          | Apache 2.0 | Vulkan headers              |

On Linux, you are required only to link against the C standard library. All other dependencies are optional and queried at run time with `dlopen`. Most of these "system" dependencies all have a long history of ABI stability and wide package manager support on the major distros.

| Library         | Purpose                        |
| --------------- | ------------------------------ |
| `libX11`        | Application / window creation  |
| `libXi`         | Relative mouse mode            |
| `libXcursor`    | PNG cursor handling            |
| `libXfixes`     | Improved copy / paste behavior |
| `libGL`         | OpenGL support                 |
| `libvulkan`     | Vulkan support                 |
| `libcurl`       | HTTP / WebSocket               |
| `libjpeg`       | Image decoding                 |
| `libpng16`      | Image decoding                 |
| `libasound`     | Audio playback                 |
| `libudev`       | Game controller support        |
| `libcrypto`     | AES-GCM, general cryptography  |
| `libssl`        | DTLS support                   |
| `libsteam_api`  | Steam WebView                  |