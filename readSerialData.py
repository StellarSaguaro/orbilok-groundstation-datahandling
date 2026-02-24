#
# Python script to record data from a serial port
#
import time
import serial
import os.path

# Create a file to indicate the script is running
#	User can delete this file to stop the script
runFile = open('readingSerialData','w')
runFile.write('readSerialData.py is running...')
runFile.close()

# Open communication with serial port
#   Update with correct COM# and BAUDRATE
ser = serial.Serial('COM5', 9600)

# Open output file for raw serial data
serFile = open('serialData.log','w')

# Temporary timer to prevent infinite while loop
start = time.time()
now   = time.time()

# Read from serial port and write to file
#   Continue to run until file 'readingSerialData' is deleted
while (os.path.isfile('readingSerialData')):
	try:
		message = ser.readline().decode('utf-8').strip('\r\n')
		print(message)
		pData = message.split(',')
		serFile.write(str(message))
		serFile.write('\n')
		
		pFile = open(pData[0]+'_loc.txt','w')
		pFile.write(pData[2]+','+pData[4]+','+pData[5]+','+"%1.6f"%(float(pData[6])*3.28084-1240))
		pFile.close()
		
		# Temporary file to test multiple tracking nodes - REMOVE!!!
		tFile = open('TEMP_loc.txt','w')
		tFile.write(pData[2]+','+"%1.6f"%(float(pData[4])+.0001)+','+"%1.6f"%(float(pData[5])+.0001))
		tFile.close()
		
	except:
		print('Unable to read data. Re-trying to open port...')
		ser.close();
		try:
			ser = serial.Serial('COM3', 9600)
		except:
			print('Unable to open port at this time...')
		
		time.sleep(1)
	
	now=time.time()

serFile.close()
ser.close()
