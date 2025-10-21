
    https://github.com/alienatedarchi/Efficient-2D-Range-Search-Using-Segment-Trees.git
def mergelist(l1,l2):
    
    l = []
    k = 0 
    m = 0
    found = 0 
    for i in range(len(l2) + len(l1)):
        
        
        if l1[k][1]>l2[m][1]:
            if m == len(l2)-1 :
                l.append(l2[m])
                l.append(l1[k])
                
                k+=1
                found  = 1 
                break 
            else:
                l.append(l2[m])
                m+=1
        else :
            if k == len(l1)-1 :
                l.append(l1[k])
                l.append(l2[m])
                m+=1
                found  = 2 
                break 
            else:
                l.append(l1[k])
                k+=1
    if found != 0 :
        if found == 1 :
            l.extend(l1[k:])
        else :
            l.extend(l2[m:])
    return l
    

class PointDatabase:
    def  __init__(self, pointlist):
        if(len(pointlist)>0):
            pointlist.sort()
            self.index = [None]*(4*len(pointlist))
            self.tree = [None]*(4*len(pointlist))
            self.pointlist = pointlist
            self.build(pointlist,0,0,len(pointlist)-1)
            self.ylists(pointlist,0)
        else : 
            self.index = []
            self.tree = []
            self.pointlist= []
        


    def build(self,pointlist,v,x,y):
        if(x==y):
            self.index[v] = (x,y)
            self.tree[v] = [pointlist[self.index[v][0]]]
        else:
            
            self.index[v] = (x,y)
            self.build(pointlist,2*v+1,x,(x+y)//2)
            self.build(pointlist,2*v+2,(x+y)//2+1,y) 

        
    def ylists(self,pointlist,v):
        
        
        if self.tree[2*v+1]==None :
            self.ylists(pointlist,2*v+1)

        if self.tree[2*v+2] == None :
            self.ylists(pointlist,2*v+2)
        self.tree[v] = mergelist(self.tree[2*v+1],self.tree[2*v+2])
        

    def binarysearchx(self,q,d,pointlist,low,high ,i):
        
        (lx,rx) = (q[i]-d,q[i]+d)
        
        mid = (low + high)//2
        if (low==high) and pointlist[low][i]>= lx :
            
            return low
        elif ((low==high) and  pointlist[low][i]< lx ) or pointlist == []:
            return None
        elif high - low == 1 :
            if (pointlist)[low][i] >= lx :
                return low
            elif pointlist[high][i]>= lx and pointlist[low][i]<lx :
                return high

        elif pointlist[mid][i]>lx :

            return self.binarysearchx(q,d,pointlist,low,mid,i)     
        else: 
            return self.binarysearchx(q,d,pointlist,mid,high,i)

    def binarysearchy(self,q,d,pointlist,low,high,i):
        (lx,rx) = (q[i]-d,q[i]+d)
        
        mid = (low + high)//2
        if (low==high) and pointlist[high][i]<=rx:
            
            return high
        elif ((low==high) and pointlist[high][i]>rx) or pointlist == []:
            return None
        elif high-low ==1:
            if pointlist[high][i]<=rx:
                return high
            elif pointlist[low][i]<=rx and pointlist[high][i]>rx:
                return low 
        
        elif pointlist[mid][i] > rx : 
            return self.binarysearchy(q,d,pointlist,low,mid,i)
        elif pointlist[mid][i] <=rx : 
            return self.binarysearchy(q,d,pointlist,mid,high,i)

        
    def  searchNearby(self, q, d):
    
        validpointindex = []
        
        a = self.binarysearchx(q,d,self.pointlist,0,len(self.pointlist)-1,0)
        
        b =self.binarysearchy(q,d,self.pointlist,0,len(self.pointlist)-1,0)
        
        if a!=None and b!= None :
            validpointindex =  self.search2(a,b,0,validpointindex)
            ans = []
           
            for i in validpointindex :

                if type(self.search3(q,d,self.tree[i],i))==int :
                    pass
                else :
                    ans.extend(self.search3(q,d,self.tree[i],i)) 
            return ans            
        return []

    def search3(self,q,d,tree,v):
        (ly,ry) = (q[1]-d,q[1]+d)
        l = tree
        
        a = self.binarysearchx(q,d,l,0,len(tree)-1,1)
        b = self.binarysearchy(q,d,l,0,len(tree)-1,1)
        
        if a!=None and b!= None :
            return l[a:b+1]
        else :
            return 1


    def search2(self,a,b,v,list):
        
        if 1 : 
            if a>self.index[v][1] or b<self.index[v][0]:
                pass
            elif self.index[v][0]>=a and self.index[v][1]<=b:
                
                list.append(v)
                
            else :
                (self.search2(a,b,2*v+1,list))
                (self.search2(a,b,2*v+2,list))
        
        return list

