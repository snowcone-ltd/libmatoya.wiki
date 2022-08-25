### Graphics Objects  

Use the following types when performing quad or UI drawing operations:

| Name            | D3D9                  | D3D11                   | Metal                 | OpenGL/GLES                     |
| --------------- | --------------------- | ----------------------- | --------------------- | ------------------------------- |
| `MTY_Device *`  | `IDirect3DDevice9 *`  | `ID3D11Device *`        | `id<MTLDevice>`       | `NULL`                          |
| `MTY_Context *` | `NULL`                | `ID3D11DeviceContext *` | `id<MTLCommandQueue>` | `NULL`                          |
| `MTY_Surface *` | `IDirect3DSurface9 *` | `ID3D11Texture2D *`     | `id<MTLTexture>`      | `GLuint *` (Framebuffer Object) |

[`MTY_WindowGetContext`](MTY_WindowGetContext) returns the following types for OpenGL/GLES:

| Platform   | OpenGL/GLES `MTY_Context *` |
| ---------- | --------------------------- |
| Windows    | `HGLRC`                     |
| Android    | `EGLContext`                |
| macOS      | `NSOpenGLContext *`         |
| iOS / tvOS | *Coming soon!*              |
| Linux      | `GLXContext`                |
| Web        | `NULL`                      |
