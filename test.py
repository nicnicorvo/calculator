# Multiplication without using multiply operator (*)
def multiply(startNum, multiplyBy):
	totalNum = 0
	for i in range(0, multiplyBy):
		totalNum += startNum
	return totalNum

# Exponents without using exponent operator (**)
def exponent(startNum, power):
	totalNum = 1
	for i in range(1, power + 1):
		totalNum *= startNum
	return totalNum

# TO-DO: Debug inputs
if __name__ == "__main__":
	firstNum = 0
	secondNum = 0
	print("Hello World!")
	print("Enter the first number: ")
	input(firstNum)
	print("Enter the second number: ")
	input(secondNum)
	print(multiply(firstNum, secondNum))
	print(exponent(firstNum, secondNum))