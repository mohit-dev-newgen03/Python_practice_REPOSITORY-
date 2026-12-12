Hey devs, For the first time, I have to learn to take data from any file and work with it, and in this folder I will do exactly that—here, I will do some work or the other with a CSV file and the data inside it. Within this same folder, and whatever tools there will be and their files, I will save them right here.


# Tool 1 : Appraisal function, clearing, validating real employees and writing in new csv.
## [The coding file where's the program](appraisal.py)
### [Here's the employees raw data](employees.csv)
### [Here's the approved and cleared employees data](bonus_payout.csv)

This program, although it won’t be that tough or that difficult or hard-level like the folder name, for big developers and industry experts—

but for me it was unique and difficult.
Because I wrote this code myself, learning only and only from tutorials, and I got stuck in a lot of places, errors troubled me in a lot of places, and it took me 2 days to write this code (a little on the first day and a little more on the next day), and I searched the things I felt I needed myself, according to the rules, but I didn’t take any guidance at all.

This program takes raw data from a raw CSV file using “with open as” file reader and csv DictReader, puts the raw data inside into a list.
Then we validate that list in a function whose name is “cleaning fake employees,” and in it we remove all the wrong employees along with their wrong salary data and ratings, along with the valid department names, and we append all the correct employees, valid employees, into a new cleaned employees list, and at the end we return it.

After that we apply business logic in a separate function whose name is “employees_appraisal_fnc”—whatever employee’s salary is below 1 lakh and rating is above 4.0, they will get a bonus (appraisal), and all those employees’ data will be put into a new CSV file whose name is bonus payout csv.

In the end, I enjoyed it, writing the program really, truly—there was a little frustration and distraction because of which I couldn’t write the code in one go, but yes, I did it myself, and this is one of my milestones.