def main():
	
	print(fib(4_000_000))
	
def fib(end):
	a=0
	b=1
	s=0
	sum=0
	
	while s <= end:
		s = a+b
		a=b
		b=s
		
		if s%2 == 0:
			#print(f"even fibonacci = {s}")
			sum += s
		
	return sum
	
main()