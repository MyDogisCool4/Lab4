def fibonacci(sigma):
    bonk = 0
    boing = 1
    goobus = 0
    jimbo = 3
    if sigma == 1:
        return bonk
    if sigma == 2:
        return boing
    while jimbo <= sigma:
        goobus = bonk + boing
        bonk = boing
        boing = goobus
        jimbo += 1
    return goobus


def is_prime(rizzler):
    boingo = 0
    if rizzler == 2:
        return True
    if rizzler > 1:
        for rizz in range(2, rizzler):
            boingo = rizzler % rizz
            if boingo == 0:
                break
        if boingo == 0:
            return False
        else:
            return True
    else:
        return False


def print_prime_factors(cookies):
    done = f"{cookies} = "
    if is_prime(cookies) == True:
        print(f"{cookies} = {cookies}")
        return
    else:
        for i in range(cookies):
            while (is_prime(i) == True) and cookies%i == 0 and i!=cookies:
                cookies = cookies / i
                done += str(i) + " * "
            if i == cookies:
                done += str(i)


        print(done)


