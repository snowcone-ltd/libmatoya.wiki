Draw a quad with a raw image and [`MTY_RenderDesc`](MTY_RenderDesc).  

```C  
bool MTY_RendererDrawQuad(
    MTY_Renderer *         ctx,
    MTY_GFX                api,
    MTY_Device *           device,
    MTY_Context *          context,
    const void *           image,
    const MTY_RenderDesc * desc,
    MTY_Surface *          dst
);
```  
## Parameters  
**`ctx` (`MTY_Renderer *`)**  

An `MTY_Renderer`.  
###  
**`api` ([`MTY_GFX`](MTY_GFX))**  

Graphics API used for this operation.  
###  
**`device` ([`MTY_Device *`](Generic-Objects))**  

See [Generic Objects](Generic-Objects).  
###  
**`context` ([`MTY_Context *`](Generic-Objects))**  

See [Generic Objects](Generic-Objects).  
###  
**`image` (`const void *`)**  

The raw image.  
###  
**`desc` ([`const MTY_RenderDesc *`](MTY_RenderDesc))**  

Description of the raw image and how it should be rendered.  
###  
**`dst` ([`MTY_Surface *`](Generic-Objects))**  

The output drawing surface. See [Generic Objects](Generic-Objects).  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Render](Render)  

