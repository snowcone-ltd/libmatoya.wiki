UI draw command list.  

```C  
typedef struct {
    MTY_Cmd *  cmd;
    MTY_Vtx *  vtx;
    uint16_t * idx;
    uint32_t   cmdLength;
    uint32_t   cmdMax;
    uint32_t   vtxLength;
    uint32_t   vtxMax;
    uint32_t   idxLength;
    uint32_t   idxMax;
} MTY_CmdList;
```  
## Members  
**`cmd` ([`MTY_Cmd *`](MTY_Cmd))**  

List of commands.  
###  
**`vtx` ([`MTY_Vtx *`](MTY_Vtx))**  

Vertex buffer data.  
###  
**`idx` (`uint16_t *`)**  

Index buffer data.  
###  
**`cmdLength` (`uint32_t`)**  

Number of commands.  
###  
**`cmdMax` (`uint32_t`)**  

Size of the `cmd` buffer, used internally for deduping.  
###  
**`vtxLength` (`uint32_t`)**  

Total number of vertices.  
###  
**`vtxMax` (`uint32_t`)**  

Size of the `vtx` buffer, used internally for deduping.  
###  
**`idxLength` (`uint32_t`)**  

Total number of indices.  
###  
**`idxMax` (`uint32_t`)**  

Size of the `idx` buffer, used internally for deduping.  
###  
## See also  
[Module: Render](Render)  

