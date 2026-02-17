m=int(input("enter number of resource requests:"))
resources_requests=[]
for i in range(m):
    n=int(input("number of resources:"))
    resources_requests.append(n)
low_demand=[]
moderate_demand=[]
high_demand=[]
invalid_requests=[]
valid_requests=0
for i in resources_requests:
    if i<0:
        invalid_requests.append(i)
    elif i==0:
        valid_requests+=1
    else:
        valid_requests += 1
        if 1 <= i <= 20:
            low_demand.append(i)
        elif 21<=i<=50:
            moderate_demand.append(i)
        else:
            high_demand.append(i)
name="Layachandana"
name_without_spaces=name.replace(" ","")
L=len(name_without_spaces)
PLI=L%3
removed_count=0
if PLI==0:
    removed_count=len(low_demand)
    low_demand=[]
elif PLI==1:
    removed_count=len(high_demand)
    high_demand=[]
else:
    removed_count=len(low_demand)+len(high_demand)
    high_demand=[]
    low_demand=[]
print("length of the name without spaces(L):",L)
print("PLI Value:",PLI)
if PLI==0:
    print("Applied Rule: Rule A (Low demand removed)")
elif PLI==1:
    print("Applied Rule: Rule B (High demand removed)")
else:
    print("Applied Rule: Rule C (Only Moderate Demand Kept)")
print("Final lists after filtering:")
print("Low demand:",low_demand)
print("Moderate demand:",moderate_demand)
print("High demand:",high_demand)
print("Invalid requests:",invalid_requests)
print(" ")
print("total valid requests:",valid_requests)
print("Requests removed due to PLI:",removed_count)