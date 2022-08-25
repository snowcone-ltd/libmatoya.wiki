Vulkan specific device handles.  

```C  
typedef struct {
    void *       device;
    const void * physicalDeviceMemoryProperties;
} MTY_VkDeviceObjects;
```  
## Members  
**`device` (`void *`)**  

VkDevice  
###  
**`physicalDeviceMemoryProperties` (`const void *`)**  

VkPhysicalDeviceMemoryProperties  
###  
## See also  
[Module: Render](Render)  

