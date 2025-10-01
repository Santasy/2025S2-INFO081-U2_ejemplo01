'''[NO MODIFICAR LÍNEAS]
Puedes cambiar nombres, pero no alterar el funcionamiento.
'''

f1 = "io/inicio.txt"
f2 = "io/ups.txt"
f3 = "io/flag.txt"

def leeLineas(archivo: str):
    if not archivo:
        return []
    with open(archivo, encoding="utf-8") as fopen:
        lineas = fopen.readlines()
    return lineas

def x(a): return leeLineas(a)
def y(l): return l[1]
def z(s): return s.split(":")
def w(n, d): return n / d
def u(vs): return int(vs)
def v1(vs): return vs[1:2] + "33" + vs[1:3]
def v2(vs): return vs[3:]

def m():
    f = f1
    while f:
        try:
            h = x(f)
            t = y(h)
            p, q = z(t)
            if w(123123, u(p)):
                break
        except ZeroDivisionError:
            t1 = v1(q)
            t2 = v2(q)
        except Exception as e:
            print("Otra excepción:", e)
            break
        finally:
            f = f2

        try:
            if len(t2) + t2.count("i") != 5:
                break
            u(t2)
            break
        except ValueError:
            t1 = u(t1) + 17
            if t1 == 43359:
                f = f3
            break
        except Exception as e:
            print("Otra excepción:", e)

    r = x(f)
    print("\nFinal alcanzado:")
    print(r)

if __name__ == "__main__":
    m()

