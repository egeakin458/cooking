# inner functions demonstration.
# def parent():
#     print("Printing from parent()")

#     def first_child():
#         print("printing from first_child()")

#     def second_child():
#         print("printing from second_child()")

#     second_child()
#     first_child()


# -------------------------------------------------------

# returning reference to inner function
# def parent(num):
#     def first_child():
#         return "Hi, I'm Ece"

#     def second_child():
#         return "Call me Ege"

#     if num == 1:
#         return first_child
#     else:
#         return second_child

#--------------------------------------------------------
