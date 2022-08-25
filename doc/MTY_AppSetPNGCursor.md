Set the app's cursor to a PNG image.  

```C  
void MTY_AppSetPNGCursor(
    MTY_App *    ctx,
    const void * image,
    size_t       size,
    uint32_t     hotX,
    uint32_t     hotY
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`image` (`const void *`)**  

A buffer holding a compressed PNG image.  
###  
**`size` (`size_t`)**  

Size in bytes of `image`.  
###  
**`hotX` (`uint32_t`)**  

The cursor's horizontal hotspot position.  
###  
**`hotY` (`uint32_t`)**  

The cursor's vertical hotspot position.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

