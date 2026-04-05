from sys import argv

bookList= ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy",
			"Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings",
			"2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther",
			"Job","Psalm","Proverbs","Ecclesiastes","Song of Solomon",
			"Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel",
			"Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum",
			"Habakkuk","Zephaniah","Haggai","Zechariah","Malachi",
			"Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians",
			"2 Corinthians","Galatians","Ephesians","Philippians",
			"Colossians","1 Thessalonians","2 Thessalonians","1 Timothy",
			"2 Timothy","Titus","Philemon","Hebrews","James","1 Peter",
			"2 Peter","1 John","2 John","3 John","Jude","Revelation"]

def convert(line):

	parsed=line.split("\t")

	code = parsed[0]
	bookNum = int(parsed[1])-1
	chapterNum = parsed[2]
	verseNum = parsed[3]
	text = parsed[4]

	bookName = bookList[bookNum]
	# print(bookName.strip(), " ", chapterNum.strip(), ":", verseNum.strip(), " ", text)

	output = str(bookName) + " " + str(chapterNum) + ":" + str(verseNum) + " " + str(text)
	return str(output)



#-------------------------------------------
# main

if argv[1:]:
	#Read inputfile and set outputFileName
	inputFileName = str(argv[1]).strip()
	outFileName = inputFileName[:-4] + ".vpl"

else:
	print("Please give an input filename. (Ex.python bibleConverter.py Input.txt )")
	exit()

outFile = open(outFileName, 'w')
# clears the outputfile
outFile.truncate()
# input = open(inputFileName, 'r')

i=1
with open(inputFileName) as f:
	for line in f:
		if i<=72:
			pass
		else:
			output = convert(line)
			outFile.write(output)
		i+=1

outFile.close()
