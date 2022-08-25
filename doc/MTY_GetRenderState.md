Get the current rendering context state.  

This function can be used to snapshot the current context state before rendering with `libmatoya`.

 [`MTY_GFX_METAL`](MTY_GFX) is stateless and using `MTY_RenderState` has no effect.  

```C  
MTY_RenderState *MTY_GetRenderState(
    MTY_GFX       api,
    MTY_Device *  device,
    MTY_Context * context
);
```  
## Parameters  
**`api` ([`MTY_GFX`](MTY_GFX))**  

Graphics API used for this operation.  
###  
**`device` ([`MTY_Device *`](Generic-Objects))**  

See [Generic Objects](Generic-Objects).  
###  
**`context` ([`MTY_Context *`](Generic-Objects))**  

See [Generic Objects](Generic-Objects).  
###  
## Return value  
**`MTY_RenderState *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_RenderState` must be destroyed with [`MTY_FreeRenderState`](MTY_FreeRenderState).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Render](Render)  

