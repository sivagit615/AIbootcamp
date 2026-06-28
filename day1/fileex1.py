#count words and lines in a file
def count_words_and_lines(filename):
    try:
        with open(filename,"r") as file:
            lines=file.readline()
            line_count=len(lines)
            word_count=sum(len(line.split())for line in lines)
            print(line_count)
            print(word_count)
    except FileNotFoundError:
        print("file not found")        
count_words_and_lines("sample.txt")       