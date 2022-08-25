Decompress an image asynchronously into RGBA.  

This function is synchronous and functionally equivalent to [`MTY_DecompressImage`](MTY_DecompressImage) on all platforms except the Web.  

```C  
void MTY_DecompressImageAsync(
    const void *  input,
    size_t        size,
    MTY_ImageFunc func,
    void *        opaque
);
```  
## Parameters  
**`input` (`const void *`)**  

The compressed image data.  
###  
**`size` (`size_t`)**  

The size in bytes of `input`.  
###  
**`func` ([`MTY_ImageFunc`](MTY_ImageFunc))**  

Function called after decompression is finished.  
###  
**`opaque` (`void *`)**  

Passed to `func` when it is called.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Image](Image)  

