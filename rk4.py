

from sympy import symbols, sympify, latex

x, y = symbols("x y")

def f(expr, x_value, y_value):

    try:

        return float(
            expr.subs({
                x: x_value,
                y: y_value
            })
        )

    except Exception:

        raise ValueError("Invalid mathematical expression.")




def build_step(name, formula, x_val, y_val, h, expr, value):

    substituted = expr.subs(
        {
            x: x_val,
            y: y_val
        },
        evaluate=False
    )

    evaluated = expr.subs(
        {
            x: x_val,
            y: y_val
        }
    )

    return {

        "title": name,

        "formula": formula,

        "evaluate": f"f({round(x_val,6)}, {round(y_val,6)}) = {round(float(evaluated),6)}",

        "substitute_formula":
            f"{name} = {h} × ({latex(substituted)})",

        "compute":
            f"{name} = {h} × {round(float(evaluated),6)}",

        "answer":
            round(value,6)

    }



def rk4(equation, x0, y0, h, xn):

    table = []

    if h <= 0:
        raise ValueError("Step size must be greater than zero.")

    if xn <= x0:
        raise ValueError("Final x must be greater than initial x.")


    equation = equation.replace("^","**")
    expr = sympify(equation)

    steps = int((xn - x0) / h)

    for _ in range(steps):

        k1 = h * f(expr, x0, y0)

        k2 = h * f(
            expr,
            x0 + h/2,
            y0 + k1/2
        )

        k3 = h * f(
            expr,
            x0 + h/2,
            y0 + k2/2
        )

        k4 = h * f(
            expr,
            x0 + h,
            y0 + k3
        )

        y_new = y0 + (k1 + 2*k2 + 2*k3 + k4)/6

        table.append({

            "x": round(x0,6),

            "y": round(y0,6),

            "h": h,

            "equation": equation.replace("**","^"),

            "k1": build_step(

                "k1",

                "k1 = h × f(x,y)",

                x0,

                y0,

                h,

                expr,

                k1

            ),

            "k2": build_step(

                "k2",

                "k2 = h × f(x+h/2,y+k1/2)",

                x0+h/2,

                y0+k1/2,

                h,

                expr,

                k2

            ),

            "k3": build_step(

                "k3",

                "k3 = h × f(x+h/2,y+k2/2)",

                x0+h/2,

                y0+k2/2,

                h,

                expr,

                k3

            ),

            "k4": build_step(

                "k4",

                "k4 = h × f(x+h,y+k3)",

                x0+h,

                y0+k3,

                h,

                expr,

                k4

            ),

            "combine":{

                "formula":

                "y(next)=y+(k1+2k2+2k3+k4)/6",

                "substitute":

                f"{round(y0,6)} + ({round(k1,6)} + 2×{round(k2,6)} + 2×{round(k3,6)} + {round(k4,6)})/6",

                "sum":

                round(k1+2*k2+2*k3+k4,6),

                "delta":

                round((k1+2*k2+2*k3+k4)/6,6),

                "answer":

                round(y_new,6)

            }

        })

        x0 = x0 + h

        y0 = y_new





    print("k1 =", k1)
    print("k2 =", k2)
    print("k3 =", k3)
    print("k4 =", k4)

    print("New y =", y_new)

    return {
        "table": table,
        "final_x": round(x0, 6),
        "final_y": round(y0, 6),
        "iterations": len(table)
    }


