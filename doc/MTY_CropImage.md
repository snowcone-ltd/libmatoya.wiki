Center crop an RGBA image.  

```C  
void *MTY_CropImage(
    const void * image,
    uint32_t     cropWidth,
    uint32_t     cropHeight,
    uint32_t *   width,
    uint32_t *   height
);
```  
## Parameters  
**`image` (`const void *`)**  

RGBA 8-bits per channel image to be cropped.  
###  
**`cropWidth` (`uint32_t`)**  

The desired cropped width.  
###  
**`cropHeight` (`uint32_t`)**  

The desired cropped height.  
###  
**`width` (`uint32_t *`)**  

Set this to the current width of `image` before calling this function. On output, set to the actual cropped width of the returned buffer.  
###  
**`height` (`uint32_t *`)**  

Set this to the current height of `image` before calling this function. On output, set to the actual cropped height of the returned buffer.  
###  
## Return value  
**`void *`**  

The cropped image.

 On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned buffer must be destroyed with [`MTY_Free`](MTY_Free).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Image](Image)  

