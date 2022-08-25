UI vertex.  

```C  
typedef struct {
    MTY_Point pos;
    MTY_Point uv;
    uint32_t  col;
} MTY_Vtx;
```  
## Members  
**`pos` ([`MTY_Point`](MTY_Point))**  

Vertex position.  
###  
**`uv` ([`MTY_Point`](MTY_Point))**  

Vertex texcoord.  
###  
**`col` (`uint32_t`)**  

Element color.  
###  
## See also  
[Module: Render](Render)  

