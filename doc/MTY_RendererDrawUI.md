Draw a UI with [`MTY_DrawData`](MTY_DrawData).  

```C  
bool MTY_RendererDrawUI(
    MTY_Renderer *       ctx,
    MTY_GFX              api,
    MTY_Device *         device,
    MTY_Context *        context,
    const MTY_DrawData * dd,
    MTY_Surface *        dst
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
**`dd` ([`const MTY_DrawData *`](MTY_DrawData))**  

The UI draw data containing a full frame of commands.  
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

