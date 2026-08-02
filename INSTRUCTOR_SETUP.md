# Οδηγίες δημοσίευσης στο GitHub

1. Δημιουργήστε ένα νέο **public** repository στο GitHub χωρίς README, `.gitignore` ή license.
2. Αντιγράψτε το URL του νέου repository.
3. Μέσα στον φάκελο `TaskTracker-Playground`, εκτελέστε:

```bash
git remote add origin <URL>
git push -u origin master
git push origin feature-calendar
git push origin feature-reports
git push origin bugfix-login
```

4. Επιβεβαιώστε στο GitHub ότι υπάρχουν τα branches:
   - `master`
   - `feature-calendar`
   - `feature-reports`
   - `bugfix-login`

5. Δώστε στους μαθητές μόνο το public URL του GitHub repository.

Οι μαθητές μπορούν να κάνουν clone και να εργαστούν τοπικά χωρίς λογαριασμό. Δεν θα μπορούν να κάνουν push στο δικό σας repository, κάτι που είναι αναμενόμενο για αυτή την ενότητα.
