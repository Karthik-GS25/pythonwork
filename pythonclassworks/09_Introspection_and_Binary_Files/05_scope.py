# 05 scope

global_var = "global scope vaiable"

def test_scopes():
    local_var = "local scope variable"
    print("Local: ", "local_var" in locals())
    print("Global: ", "global_var" in globals())

test_scopes()
