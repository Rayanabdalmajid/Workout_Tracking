# Workout tracker using google sheets

This program turns natural language descriptions of your exercise, like "I ran for 40 mins today", into structured data: the exercise, how long you did it, and the calories burnt.
It gets this from the Nutritionix API, then uses the Sheety API to add each workout as a new row in a Google Sheet.


## Requirements

- Python 3
- The `requests` library (`pip install requests`)
- A free (https://app.100daysofpython.dev/services/nutrition) developer account
- A free Sheety (https://sheety.co) account connected to your Google Sheet

Create a sheet with these columns, in this order, in the first row:

| Date | Time | Exercise | Duration | Calories |
|------|------|----------|----------|----------|

Then connect the sheet to Sheety and enable the POST endpoint so the program can add rows.

# Setup
Set the following enviroment variables with your own, in order for it to work. you can do so from enviroment variables in edit configration
APP_ID
API_KEY
SHEETY_USERNAME
SHEETY_PASSWORD
Sheet_endpoint
APP_ID and API_KEY come from your Nutrition and exercise account, and SHEETY_USERNAME, SHEETY_PASSWORD and Sheet_andpoint come from your Sheety project.

### How to set them

**In PyCharm:** open the dropdown next to the Run button, choose **Edit Configurations**, and type the variables into the **Environment variables** box, separated by semicolons with no spaces or quotes:

`APP_ID=your-id;API_KEY=your-key;SHEETY_USERNAME=your-username;SHEETY_PASSWORD=your-password`

**In a terminal (PowerShell):**

```
$env:APP_ID="your-id"
$env:API_KEY="your-key"
$env:SHEETY_USERNAME="your-username"
$env:SHEETY_PASSWORD="your-password"
```

Then run the program from that same terminal window.

# Optional 
these variables you can change them to customize the code to your measurements
GENDER 
AGE
WEIGHT #in kg (int)
HEIGHT # in cm (float)
