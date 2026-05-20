# Ex02 Time Table
## Date:20-05-2026

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create a static folder and inert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html.

### STEP 4
Add header row using ```<th>``` tag.

### STEP 5
Add your timetable using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM
```html
<html>
<head>
<title>Slot Timetable</title>
</head>
<body>
<center>
<img src="/static/logo.png" height="100" width="500">
</center>
<br>
<table align="center" width="500" cellspacing="3" cellpadding="2" border="2" bgcolor="yellow">
<caption><b>SLOT TIME TABLE - SUBIKSHA K (212224040332)</b></caption>
<tr align="center">
<th bgcolor="cyan">Day/Time</th>
<th bgcolor="cyan">Monday</th>
<th bgcolor="cyan">Tuesday</th>
<th bgcolor="cyan">Wednesday</th>
<th bgcolor="cyan">Thursday</th>
<th bgcolor="cyan">Friday</th>
</tr>
<tr align="center">
<th bgcolor="pink">8-10</th>
<td>FREE SLOT</td>
<td>EXPLORATORY DATA ANAYSIS</td>
<td>EXPLORATORY DATA ANALYSIS</td>
<td>FREE SLOT</td>
<td>FREE SLOT</td>
</tr>
<tr align="center">
<th bgcolor="pink">10-12</th>
<td>FREE SLOT</td>
<td>INTRO TO ML</td>
<td>FUNDAMENTALS OF WEB APPLICATION</td>
<td>CLOUD COMPUTING</td>
<td>COMPUTER ARCHITECTURE</td>
</tr>
<tr>
<th bgcolor="pink">12-1</th>
<td colspan="6" align="center">L U N C H    B R E A K </td>
</tr>
<tr align="center">
<th bgcolor="pink">1-3</th>
<td>FUNDAMENTALS OF WEB APPLICATIONS</td>
<td>FREE SLOT</td>
<td>MENTOR MEET</td>
<td>FREE SLOT</td>
<td>CLOUD COMPUTING</td>
</tr>
<tr align="center">
<th bgcolor="pink">3-5</th>
<td>FREE SLOT</td>
<td>PRINCIPLES OF CHEMISTRY IN ENGINEERING</td>
<td>INTRO TO ML</td>
<td>COMPILER DESIGN</td>
<td>COMPILER DESIGN</td>
</tr>
</table>
<br>
<table align="center" cellspacing="2" cellpadding="2" border="2">
<tr align="center">
<th>S. No.</th>
<th>Subject Code</th>
<th>Subject Name</th>
</tr>
<tr>
<td align="center">1.</td>
<td align="center">19AI414</td>
<td align ="center">FUNDAMENTALS OF WEB APPLICATION</font></b></td>
</tr>
<tr>
<td align="center">2.</td>
<td align="center">19AI555</td>
<td align="center">EXPLORATORY DATA ANALYSIS</td>
<td></td>
</tr>
<tr>
<td align="center">3.</td>
<td align="center">19AI541</td>
<td align="center">CLOUD COMPUTING</td>
</tr>
<tr>
<td align="center">4.</td>
<td align="center">19AI410</td>
<td align="center">INTRO TO ML</td>
</tr>
<tr>
<td align="center">5.</td>
<td align="center">19CS305</td>
<td align="center">COMPUTER ARCHITECTURE</td>
</tr>
<tr>
<td align="center">6.</td>
<td align="center">19CS409</td>
<td align="center">COMPILER DESIGN</td>
</tr>
<tr>
<td align="center">7.</td>
<td align="center">19CY205</td>
<td align="center">PRINCIPLES OF CHEMISTRY IN ENGINEERING</td>
</tr>
</table>
</body>
</html>
```
## OUTPUT
![alt text](<Screenshot 2026-05-20 134518.png>)

## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.
