data = []
data2 = []
summary = {}
choice_data = 0

while True:

    print()
    print("Welcome to the Data Analyzer and Transformer Program")
    print()
    print("Main Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    ch = int(input("Please enter your choice: "))

    if ch == 1:

        print()
        print("1. Enter Data Manually")
        print("2. Use Sample Data")

        x = int(input("Enter your choice: "))

        if x == 1:
            print("1. 1D Data")
            print("2. 2D Data")

            y = int(input("Enter your choice: "))

            if y == 1:

                a = input("Enter data for 1D array separated by spaces: ")
                data = list(map(int, a.split()))

                choice_data = 1

                print("Data has been stored successfully!")
                print(data)

            elif y == 2:

                r = int(input("Enter number of rows: "))
                c = int(input("Enter number of columns: "))

                data2 = []

                for i in range(r):

                    row = []

                    for j in range(c):

                        n = int(input("Enter number: "))
                        row.append(n)

                    data2.append(row)

                choice_data = 2
                print("Data has been stored successfully!")

                for i in data2:
                    print(i)

            else:

                print("Invalid choice")

        elif x == 2:

            data = [12, 34, 56, 78, 43, 21, 90]

            choice_data = 1

            print("Sample data has been stored successfully!")
            print(data)

        else:

            print("Invalid choice")


        def update_summary(*args):

            global summary

            if len(args) > 0:

                summary = {
                    "Total elements": len(args),
                    "Minimum value": min(args),
                    "Maximum value": max(args),
                    "Sum of values": sum(args),
                    "Average": sum(args) / len(args)
                }


        if choice_data == 1:

            update_summary(*data)

        print(update_summary.__doc__)


    elif ch == 2:

        def show_summary(data):

            if len(data) == 0:

                print("No data available")

            else:

                print()
                print("Data Summary:")

                print("Total elements:", len(data))
                print("Minimum value:", min(data))
                print("Maximum value:", max(data))
                print("Sum of values:", sum(data))

                avg = sum(data) / len(data)

                print("Average value:", round(avg, 2))


        if choice_data == 1:

            show_summary(data)

            print(show_summary.__doc__)

        elif choice_data == 2:

            print("This option is for 1D data only")

        else:

            print("Please input data first")


    elif ch == 3:

        def fact(x):

            """This function calculates factorial using recursion."""

            if x < 0:

                return "Invalid input"

            elif x == 0 or x == 1:

                return 1

            else:

                return x * fact(x - 1)


        n = int(input("Enter a number to calculate its factorial: "))

        print("Factorial of", n, "is:", fact(n))

        print(fact.__doc__)


    elif ch == 4:

        if choice_data != 1:

            print("Please enter 1D data first")

        elif len(data) == 0:

            print("No data available")

        else:

            def filter_data(data, n):

                result = list(filter(lambda x: x >= n, data))

                result = list(map(lambda x: x, result))

                return result


            n = int(input("Enter a threshold value: "))

            result = filter_data(data, n)

            print("Filtered Data (values >= ", n, "):", result)

            print(filter_data.__doc__)


    elif ch == 5:

        if choice_data == 1:

            if len(data) == 0:

                print("No data available")

            else:

                print()
                print("1. Ascending")
                print("2. Descending")

                x = int(input("Enter sorting choice: "))

                if x == 1:

                    data.sort()

                    print("Sorted Data in Ascending Order:")
                    print(data)

                elif x == 2:

                    data.sort(reverse=True)

                    print("Sorted Data in Descending Order:")
                    print(data)

                else:

                    print("Invalid choice")


        elif choice_data == 2:

            print("2D Data before sorting:")

            for i in data2:
                print(i)

            print()

            for i in range(len(data2)):

                data2[i] = sorted(data2[i])

            print("2D Data after sorting rows:")

            for i in data2:
                print(i)

        else:

            print("Please input data first")


    elif ch == 6:

        if choice_data != 1:

            print("Please enter 1D data first")

        elif len(data) == 0:

            print("No data available")

        else:

            def statistics(data):

                a = min(data)
                b = max(data)
                c = sum(data)
                d = sum(data) / len(data)

                return a, b, c, d


            def show_info(**kwargs):

                for i in kwargs:

                    print(i, ":", kwargs[i])


            a, b, c, d = statistics(data)

            print()
            print("Dataset Statistics:")

            show_info(
                Minimum=a,
                Maximum=b,
                Sum=c,
                Average=round(d, 2)
            )

            print(statistics.__doc__)
            print(show_info.__doc__)


    elif ch == 7:

        print("Thank you for using the Data Analyzer and Transformer Program.")
        print("Goodbye!")

        break


    else:

        print("Invalid choice")