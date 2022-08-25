Function called after decompression is finished.  

```C  
typedef void (*MTY_ImageFunc)(
    void *   image,
    uint32_t width,
    uint32_t height,
    void *   opaque
);
```  
## Parameters  
**`image` (`void *`)**  

The decompressed image on success, or `NULL` if there was an error.  
###  
**`width` (`uint32_t`)**  

The width of `image`.  
###  
**`height` (`uint32_t`)**  

The height of `image`.  
###  
**`opaque` (`void *`)**  

Pointer supplied to [`MTY_DecompressImageAsync`](MTY_DecompressImageAsync).  
###  
## See also  
[Module: Image](Image)  

