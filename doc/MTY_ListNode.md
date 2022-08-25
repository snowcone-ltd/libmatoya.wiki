Node in a linked list.  

```C  
typedef struct {
    struct MTY_ListNode * prev;
    struct MTY_ListNode * next;
    void *                value;
} MTY_ListNode;
```  
## Members  
**`prev` ([`struct MTY_ListNode *`](MTY_ListNode))**  

The previous node in the list.  
###  
**`next` ([`struct MTY_ListNode *`](MTY_ListNode))**  

The next node in the list.  
###  
**`value` (`void *`)**  

The value associated with the node.  
###  
## See also  
[Module: Struct](Struct)  

