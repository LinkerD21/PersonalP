def fatfree(weight, bodyfat):
    if not isinstance(weight, (int,float)) or not isinstance(bodyfat,(int,float)):
        raise TypeError("Not valid numbers.")
    total = weight*(1-bodyfat/100)
    return total

def stjeormen(weight, height, age):
    if not isinstance(weight, (int,float)) or not isinstance(height,(int,float)) or not isinstance(age,(int)):
        raise TypeError("Not valid numbers.")
    total = (10*weight) + (6.25*height) - (5*age) + 5
    return total

def stjeorwomen(weight, height, age):
    if not isinstance(weight, (int,float)) or not isinstance(height,(int,float)) or not isinstance(age,int):
        raise TypeError("Not valid numbers.")
    total = (10*weight) + (6.25*height) - (5*age) - 161
    return total

def cunning(fatfree):
    total = 500 + (22*fatfree)
    return total

def maintenance(rest, act_factor):
    total = rest*act_factor
    return total

def cal_target(maint, goal):
    total = maint*goal
    return total

def protein_g(weight,prot_fact):
    total = weight*prot_fact
    return total

def fat_g(targ_cal,fat_p):
    total = targ_cal*fat_p/9
    return total

def carb_g(targ_cal, protein_g, fat_g):
    total = (targ_cal-(protein_g*4)-(fat_g*9))/4
    return total
