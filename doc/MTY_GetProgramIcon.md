Get an application's program icon as an RGBA image.  

```C  
void *MTY_GetProgramIcon(
    const char * path,
    uint32_t *   width,
    uint32_t *   height
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to the application binary.  
###  
**`width` (`uint32_t *`)**  

Set to the width of the returned buffer.  
###  
**`height` (`uint32_t *`)**  

Set to the height of the returned buffer.  
###  
## Return value  
**`void *`**  

The returned buffer is RGBA 8-bits per channel.

 The returned buffer must be destroyed with [`MTY_Free`](MTY_Free).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: Image](Image)  

