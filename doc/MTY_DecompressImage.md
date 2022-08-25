Decompress an image into RGBA.  

```C  
void *MTY_DecompressImage(
    const void * input,
    size_t       size,
    uint32_t *   width,
    uint32_t *   height
);
```  
## Parameters  
**`input` (`const void *`)**  

The compressed image data.  
###  
**`size` (`size_t`)**  

The size in bytes of `input`.  
###  
**`width` (`uint32_t *`)**  

Set to the width of the returned buffer.  
###  
**`height` (`uint32_t *`)**  

Set to the height of the returned buffer.  
###  
## Return value  
**`void *`**  

The size of the returned buffer can be calculated as `width * height * 4`.

 On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned buffer must be destroyed with [`MTY_Free`](MTY_Free).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Image](Image)  

