UI draw command.  

```C  
typedef struct {
    MTY_Rect clip;
    uint32_t texture;
    uint32_t elemCount;
    uint32_t idxOffset;
    uint32_t vtxOffset;
} MTY_Cmd;
```  
## Members  
**`clip` ([`MTY_Rect`](MTY_Rect))**  

Clip rectangle.  
###  
**`texture` (`uint32_t`)**  

Texture reference.  
###  
**`elemCount` (`uint32_t`)**  

Number of indices.  
###  
**`idxOffset` (`uint32_t`)**  

Index buffer offset.  
###  
**`vtxOffset` (`uint32_t`)**  

Vertex buffer offset.  
###  
## See also  
[Module: Render](Render)  

