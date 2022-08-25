UI draw data.  

```C  
typedef struct {
    MTY_Point     displaySize;
    MTY_CmdList * cmdList;
    uint32_t      cmdListLength;
    uint32_t      cmdListMax;
    uint32_t      idxTotalLength;
    uint32_t      vtxTotalLength;
    bool          clear;
} MTY_DrawData;
```  
## Members  
**`displaySize` ([`MTY_Point`](MTY_Point))**  

Size of the viewport.  
###  
**`cmdList` ([`MTY_CmdList *`](MTY_CmdList))**  

Command lists.  
###  
**`cmdListLength` (`uint32_t`)**  

Number of command lists.  
###  
**`cmdListMax` (`uint32_t`)**  

Size of `cmdList`, used internally for deduping.  
###  
**`idxTotalLength` (`uint32_t`)**  

Total number of indices in all command lists.  
###  
**`vtxTotalLength` (`uint32_t`)**  

Total number of vertices in all command lists.  
###  
**`clear` (`bool`)**  

Surface should be cleared before drawing.  
###  
## See also  
[Module: Render](Render)  

