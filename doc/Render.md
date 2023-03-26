Common rendering tasks.  

Currently there are only two operations: drawing a quad (rectangle) intended for video frames from a player or emulator, and drawing a 2D command list intended for drawing user interfaces.

 Textures can be loaded via [`MTY_RendererSetUITexture`](MTY_RendererSetUITexture) and referenced in the [`MTY_DrawData`](MTY_DrawData) `struct` for loading images in a UI.

 When creating an [`MTY_Window`](App#basic-typedefs), the App module wraps an `MTY_Renderer` for you.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_RendererCreate](MTY_RendererCreate) | Create an `MTY_Renderer` capable of executing drawing commands. |  
| [MTY_RendererDestroy](MTY_RendererDestroy) | Destroy an `MTY_Renderer`. |  
| [MTY_RendererDrawQuad](MTY_RendererDrawQuad) | Draw a quad with a raw image and [`MTY_RenderDesc`](MTY_RenderDesc). |  
| [MTY_RendererClear](MTY_RendererClear) | Clear an [`MTY_Surface`](Generic-Objects) to a solid color. |  
| [MTY_RendererDrawUI](MTY_RendererDrawUI) | Draw a UI with [`MTY_DrawData`](MTY_DrawData). |  
| [MTY_RendererSetUITexture](MTY_RendererSetUITexture) | Set an RGBA texture image for use in [`MTY_DrawData`](MTY_DrawData). |  
| [MTY_RendererHasUITexture](MTY_RendererHasUITexture) | Check if a texture with `id` has been set. |  
| [MTY_GetAvailableGFX](MTY_GetAvailableGFX) | Get a list of available graphics APIs on the current OS. |  
| [MTY_GetDefaultGFX](MTY_GetDefaultGFX) | Get the default graphics API for the current OS. |  
| [MTY_GetRenderState](MTY_GetRenderState) | Get the current rendering context state. |  
| [MTY_SetRenderState](MTY_SetRenderState) | Restore a previously acquired `MTY_RenderState`. |  
| [MTY_FreeRenderState](MTY_FreeRenderState) | Free all resources associated with an `MTY_RenderState`. |  
### Structures  
| Name | Brief |  
| ---- | ----- |  
| [MTY_RenderDesc](MTY_RenderDesc) | Description of a render operation. |  
| [MTY_Point](MTY_Point) | A point with an `x` and `y` coordinate. |  
| [MTY_Rect](MTY_Rect) | A rectangle with `left`, `top`, `right`, and `bottom` coordinates. |  
| [MTY_Vtx](MTY_Vtx) | UI vertex. |  
| [MTY_Cmd](MTY_Cmd) | UI draw command. |  
| [MTY_CmdList](MTY_CmdList) | UI draw command list. |  
| [MTY_DrawData](MTY_DrawData) | UI draw data. |  
| [MTY_VkDeviceObjects](MTY_VkDeviceObjects) | Vulkan specific device handles. |  
### Enumerations  
| Name | Brief |  
| ---- | ----- |  
| [MTY_GFX](MTY_GFX) | 3D graphics APIs. |  
| [MTY_ColorFormat](MTY_ColorFormat) | Raw image color formats. |  
| [MTY_Filter](MTY_Filter) | Quad texture filtering. |  
| [MTY_Effect](MTY_Effect) | Quad texture effects. |  
| [MTY_Rotation](MTY_Rotation) | Quad rotation. |  
| [MTY_Chroma](MTY_Chroma) | The brief goes here. |  
