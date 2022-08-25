Function called while running [`MTY_Sort`](MTY_Sort).  

```C  
typedef int32_t (*MTY_CompareFunc)(
    const void * e0,
    const void * e1
);
```  
## Parameters  
**`e0` (`const void *`)**  

An element evaluated during [`MTY_Sort`](MTY_Sort).  
###  
**`e1` (`const void *`)**  

An element evaluated during [`MTY_Sort`](MTY_Sort).  
###  
## Return value  
**`int32_t`**  

If less than 0, `e0` goes before `e1`. If greater than 0, `e1` goes before `e0`. Otherwise, the position is unchanged.  
## See also  
[Module: Memory](Memory)  

