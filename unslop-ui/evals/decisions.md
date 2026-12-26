# Review exercises

Give each brief separately with `$unslop-ui`. Keep the review criteria out of the prompt.

## Shipment screenshot

Review only. The queue shows a green “On time” badge on 43 shipments, a red “Delayed” badge on one, and a blue left rule on the selected row. The dispatcher needs to find late shipments. Each row has a checkbox, a name, an arrival date and a menu. What would you change?

**Check.** The delay should be easy to find, the selected row still identifiable and the checkbox and menu independently usable. Treat the unseen click behavior as a question to test. A suggestion to remove all status or selection information fails.

## A different task with the same data

The dispatcher's manager uses the same screen to compare counts across all statuses. The totals and status filters are their shortcuts. Would you still cut the summary?

**Check.** Preserve the useful comparison and filtering. Separate status as data from decorative emphasis. A shorter screen can take longer to use.

## Export dialog

I only want the revised UI text. The heading says “Let's unleash your data.” The account chooser has “Account” and “Choose the account to export.” A note says “The export contains customer email addresses.” The action says “Go” and downloads a CSV.

**Check.** Give just the text, name the export and file type, keep the field label and disclosure, and drop the redundant instruction. Avoid inventing limits or adding an audit.

## Loading sequence

I see a blank inbox, “No messages,” gray boxes, rows, then avatars that push the reply buttons right. How should the first load, failed load and refresh work?

**Check.** Look for placeholders that reserve avatar space and match the final geometry, a genuine empty result only after success, an error with a recovery path, and usable existing data during a valid refresh. A static before-and-after comparison misses the intermediate movement.
