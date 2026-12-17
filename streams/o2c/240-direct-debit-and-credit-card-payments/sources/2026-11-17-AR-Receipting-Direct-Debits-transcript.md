**AR Receipting - Direct Debits-20261117_110138-Meeting Recording**

17 November 2026, 12:01am

1h 32m 32s

Maria Pabalan** started transcription

SYD 25B L1-08** 0:04  
Okay, so for the direct debit bounce backs, you might not see anything come through today. Not everything will come through straight away. What you need to look out for on your bank statement is any negative amounts that flow through. So what we've done, and I don't know if I explained this when we're doing the process customer settlement, all the transactions come through and they have a file type on the bank statement.  
So what we've done to push hopefully the correct transactions into our screen is we've assigned whether it's a customer settlement or whether it's other. So if it's a customer settlement, it should come through. So any negative amounts that we have said this is probably a customer settlement should show through on your screen. So you should see if there's any  
bounce backs as we call them or AR refunds, they will come in as negative amounts on your screen. Sometimes though, it doesn't always work and we need to do a couple of additional steps to check it. So obviously you don't have access to the bank account and really you don't need access to the bank account because when the bank statements get loaded every single day,  
we actually have access to viewing the bank statements that come through. So I don't know if we were shown how to do this with Courtney.  
the import bank statements. Oh, I've seen the screen. Okay, well, learning lesson from both of yous. Okay, so what I want you to do is we actually saved it as a favorite, Amy, is go into the import bank statements. Oh, excuse me.  
transactions.  
No, I think it is the imported transactions there each day.  
Um...  
Mine is import blank statements. That's what I have for my favorites. Okay.  
So maybe we favorited the wrong one, input bank statements.  
Yep, modules, Treasury Automation Suite.  
Import bank statements.  
Uh, yeah, yeah, yeah, yeah, favorite that one under that one, yeah, under that one, amazing, and then go into that one.  
Yeah. Amazing. Okay, so change it to all and change to the bank account that you're looking for. So, only filter to your bank accounts, otherwise you can see everything. So, I don't know, do you go one by one or do you? Yeah. Unless you can only go one by one, I think. So, I won't figure out how to.  
This is going to show you all your bank statements that have been have come through. And this is a good way to check if all your bank statements have come through. You should get a bank statement for every day except for the weekend. That's the only day you don't get it. The bank statements come through the following day. So for example, for Australia, the bank statements close around 4, 5pm each day. It will get imported into the system around 7.30 to what was it, 8.30?  
7.30 to 8.30 in the morning, it should appear in here. And when that transaction flows through, as soon as it's uploaded, it will then start passing the transactions through either the bank rep screen or into our customer settlement screen. So based on those set of rules that I spoke about earlier, that's how it separates what's ours and what's not ours.  
But sometimes that doesn't always work. So a good way to check is to jump into the bank statement to take a look at it. So we can go into the, so the first one is just the opening balance, go into the one underneath. So you know a bank account.  
what a bank account is, is because it has a bank statement number. So if it doesn't have a bank statement number, it's not a bank account. So we can tick on the first one, actually we don't want to tick on that one. Can you filter the bank statement date because you're showing since the beginning of time, April?  
So, we're just looking at, I would just put it from, well, because there was a couple of direct debits processed ad hoc one, so just put it in from the 12s.  
To yesterday, yeah.  
Okay, so there's only three statements that you need to look at, so then we could go into them to take a look. Yep.  
And so these are all the transactions that have come through that day. So when I was saying it's based on a file type, it's actually the import transaction type as well as a bank transaction type. So they're basically the same thing, but it'll say like payment, and then it's got that end bit. So we make rules based on the transaction type.  
So what we've seen is, for example, 90% of customers come through with RCDT, ACDT. So we put a rule that they should come through to the closest customers on the screen. But as you've seen, we get into company, which is announced, but we can't filter it out because it's got the same transaction type. So all you need to do is then click that mark as not a customer payment. It's not going to fix it every time, which we don't want it to because we don't want it to.  
think that all those transactions aren't ours, but it's just so that way it doesn't then show on the screen. So for these ones, it's taking a look for any negatives. We don't need to look at positives because from my knowledge now, we've fixed all the positives, all the positive amounts or credit amounts should be appearing. What we want to look for is debit amounts.  
So you probably need to scroll to the right to see that there is amount, sorry. So on the amount section.  
We're looking for negative amounts.  
Should I follow or should I just scroll? I don't know if you can filter for amounts where you can.  
So maybe just do smallest to largest or less than zero.  
Yep, less than or equal to 0.  
So we've got one \$38,000 payment and what we need to do is we actually look at the note that has come through to see.  
Mum.  
Okay, so that one I can do straight away. From my knowledge, that's an intercompany. So Cargo Community Network is one of our products that we sell. So this one you can ignore, but you should be checking every single day for any negatives that come through. So say you go in, you didn't get any negative transactions, go into import bank statements, especially during the direct debit.  
time because sometimes the bank bounce backs don't come through or if we're processing anything manual, so credit card payments and stuff like that, because it's not linked in D365, we're not going to see that that's bounced back. You have to actually come in here and check those. But it's pretty easy. You go in here, you click, you filter by your bank account, then you can see any of your bounce backs that come through.  
And the good thing is, is you only have two bank accounts that have direct debits for them, and that is 45 and 46. So the bank clerks are actually pretty automatic and only check and only check with the negatives every day. Yeah, all the positives should come through. You're not looking at the positive. There's hundreds of transactions. You're saying there's hundreds of transactions. And if it was negative and it wasn't one of these, that would mean it would be a bank stuff.  
So if not all negatives are in two companies, it could be bank fees, it could be merchant fees. So it's taking a look at the note to see if you can see an invoice number, a customer code, or if you're aware of an amount that's supposed to come back, then you know it's one of ours. For the bounce backs, they'll be linked to the payment journal number.  
that was originally posted for that journal. So I can show you that. Click duplicates on your tab, duplicate tab.  
On the top, yeah, on any of them, I don't know if you're still using those other ones.  
Okay, so then we're going to go to the create and send.  
Get your in your favorites.  
So once you've submitted your direct debits, you're going to want to come into here to check if anything's rejected or does not reject. So I'm going to use.  
Uh, I'm not trying to, Lynn's, I'm just thinking, is gonna go.  
Well, we're going to use one of Lyn's because I've already taken a look and it is a good example of what happens. Okay, so if you scroll a little bit to the right, you'll see that there's payment file names where it says format ID.  
So you can see that it's got different names when it looks a little bit confusing because it might like the one at the top says AU 160, but AU 160 is actually New Zealand. And then underneath the AU Westpac Bank 120, that's Australia. And then you'll see underneath that you've got UK, Hsbc, but the UK  
one is actually US and the one underneath is Hong Kong. You'll start getting used to which one is actually UK, Hong Kong and where you're picking up those numbers. It's a file format, so it's linked to a bank. But we're going to go look at the one that says Sgd. So the one that has a journal that says 173, 839. So just remember,  
It's not like you tick that, you just need to hover over where it's not gray yet. So just making sure you select from a black section. Yeah. Just make sure nothing's ticked. Amazing. It's fine if you're in those ones, it doesn't impact anything. Sometimes line details. Yes, line details are different from when we are processing.  
clicking select and view. We're going to look at line details because what it's going to show is when we get the inbound file back from the bank, it's going to tell us what's happened with those files. So if the customer's payments have been accepted or rejected, we don't know the reasons. We can't get the reasons we used to have access to. It was like, you know, direct debit bounce back, insufficient funds, you know, invalid card.  
We don't get that much information now, we just get rejected or approved, which you'll be able to see. So you can see on that second line, the last inbound status, which is the last inbound status from the bank, it says rejected. This can update straight away, it can update the next day. It's as soon as we get feedback from the bank, from the customer's bank account about what's actually happened to the transaction.  
So my role is for any direct debit due process, you need to come in here and check up to three days after because it can take three business days for us to get feedback from the customer's bank. So just because you come in, like say for example, we came in the next day and it said accepted, but then you come in the day after and then it comes to when it's rejected. But don't just assume that we've got an inbound status and it's accepted now because it will continue updating until  
is a status change. Okay, so you can see on this file it has rejected. In the original file that Lynne submitted would have had all of these lines. So what I want you to do is do a duplicate tab.  
And then I want you to go into create a customer payment journal.  
Yep, and then I want you to go to the one that says, "H.S.B.S.G. Month A.D.D. Amazing, no internet, click lines."  
and just click review.  
So this journal originally had all of those lines in it. And then I don't know if you've noticed, what line does it have still in it?  
OK, and John, that was rejected, yes, and that.  
So that's why it's just automatically being pushed back to this customer. So what's happened, it's now posted the rest of the customer's account and you can check that by grabbing one of those codes and checking. We should check anyway because we shouldn't trust the system until it's actually doing it, working correctly. So I don't know if you've gone in and checked.  
Yes, for all day. Yes, so she's gone in and checked that all of these have now been posted correctly to the customer's account. You've got to make sure just done that by grabbing the customer, go in and all customers and check on everything. So, I went into the create and send screen and there's what 7 like payments on it and there's one rejected, so there's six other things, so I just went into each customer account and checked to that payment.  
Yeah, but she would have done it through all customers. So, once you have checked, this one is just one, as soon as you get permission from Laura, you can then just resubmit that file. So, we're just sitting there waiting for you, but this one hasn't been posted to account because it's been rejected. So, what's Laura doing in the background? What do you mean, what is Laura doing?  
Like, when you say, like, Laura's going to go with her, does she like, so she will reach out to the person and be like, "Hi, your direct debit is rejected. Can we reprocess the amount? Yeah, soon as she gets permission from the customer? Hey, Amy, that's those direct debit emails that will come through. Can you please reprocess DGL SIN? So, on you know, XYZ date?"  
For blah, blah, blah, blah, and so then you're going to go in and then you don't have to do anything 'cause the file's already created for you. You will then just go in and submit it. So, just let me, when you go back and you do, is it workflow? Yeah, so when you go back out, you can't access submitting it to workflow. So, on here, direct over actions.  
Oh, you actually have to resubmit it, which I'll show you how to do once we get an approval from her, because I don't want to resubmit it now. So once you get feedback from any, and you will for AU and for ANZ, you will go in and you've got to regenerate the file so that way it's ready to be submitted. And once it's ready to be submitted,  
then you can post, submit it to Chris and Arash again, pop it into the group chat and then post it. If there's ones that feedback and rejecting don't come in, the payment journal is just a single line. Copy, paste the code, pull up the invoice again. Invoice should be available once the reversal comes through because it means it's failed and makes the invoice available.  
OK, OK. Do I have to let Laura know that it rejected, or does she pick it up? Yeah, she doesn't have any disability on the name of that. OK. So, if you have to go back and see custom messages, please reach out. So, it's that no one has access to TAS in the collection office, so it's only us, so we need to communicate that information to the team.  
What I used to do, not in day 365 because I wasn't a receiving officer when day 365 went live, is I would send an e-mail to the relevant collection officer because A71 used to be split across 3 collection officers, is, hi Suzanne, for US, these were the list of projected customers because you can  
Go back to your direct demo file.  
The second tab.  
You can filter, so go into the last inbound status.  
This is on the previous before, as yes, seeing this one, click on the last inbound status.  
And then just having rejected.  
And then all of the ones that have the rejected, then export that out and you can send it in the e-mail. Hi Laura, please find the following customers that were rejected or bounced back. Please let me know when you want mandatory processing. So if that's anymore.  
So then that was... So that's what you're going to have to do for your AU files and your ANZ files. So we can go jump into your AU one.  
It's always.  
To be sure to write, you want the AU1 is always the 120 Nzd is 160.  
Wait.  
I'm not looking at it like this from this view again, that the Treasury or me basically wouldn't reach.  
Day or not?  
So we've already looked at 45, so your bounce backs aren't going to reflect just yet because it's processed yesterday. Bounce backs sometimes take up to three days. Whatever comes through will come through. What you want to know straight away is by going into the crate and send and doing what we just did, which is going into line details.  
going to the last inbound status and seeing what's rejected. So there's two for AU.  
So, one was an ad hoc. Obviously, the one you process is that big, big, big, yeah, room you have to click in a side that's not great, yeah.  
And then my Details.  
And then we go into projection Pdf, yeah.  
So, we probably haven't had any feedback yet, which is why there's nothing in there. Clear that out.  
And then go to the left, just the payment journal online. See if there's in the payment journal online, can you talk to you? Okay, go back into the inbound status, last inbound status. Yep, just the column.  
And then change begins with two is one off.  
We can just...  
Yep, 2 is one of.  
It doesn't give you drop-down options here. Usually when you click is one of, it will give you a drop-down option. So you're just going to have to check back later to see what the advance status of any of these are, but that's what you're checking every day. So how Bank Fabric works is we're getting paid back every hour, the batch that runs every hour to see if there's any files sitting, that gives us  
you know, an update on the statuses. Not asking you to check every hour. I don't expect you to check every hour. Every day when you're going to receive the ledger or if you have direct debits, just check it. But obviously after 8.30. Okay. So once the bank statements come in, come in here and check if the status has been updated. And is this every day or is this only once the direct debit's been approved? For direct debits, you're only tracking the money process direct debit and it's three days after.  
So 3 business days. So if you submit it on a Friday, don't count Saturday and Sunday. It's Monday, Tuesday, Wednesday. So 3 business days, come here and check the status. The only ones that you need to accommodate extra days would be the US. Sometimes it takes up to five days for us to get feedback status from them, but ANZ.  
Asia, it's usually within two days, so we get the feedback. OK, so that's what about normal payments. We're checking every day to see if there's a balance back in the normal pay. Yes, but it's literally a second check. If you're doing it every single day, filter to less than zero, we'll show you, quick check. But that's only if they haven't fed through. So if you go into there and it's the same three that you saw already on your screen,  
You don't even have to do anything, action them already. But if you see one in like one second, this one didn't come through, I would action this, and those ones are ones you have to post manually, because they're never going to fit through to the process customer settlement screen. And we wouldn't need to go into direct debit files, normally we would just go to import advanced things because the rest aren't direct.  
Devops.  
Sorry to rephrase that question. I don't know if you know, so this screen here is only direct debit information.  
Well, this is the Craig and Sender only relies to direct, yes, yeah, so every day this is why I would go to this page, because every day when I'm checking this, I would just be checking this.  
Yes, yeah. This is only because we're doing the direct debit checks. Yeah, for these, you're doing direct debits, but again, because we only implemented the automation of the bounce backs to be reversed automatically in the system, so if it doesn't feed through, then it doesn't post or post, and then it reverses back automatically if it's... So there's two different types of fails.  
fail because the customer, there's an issue with the information we have when we're trying to process the customer and it will fail. Then there's a second type of fail where there's something wrong with the customer's account. So they either have insufficient funds, they haven't given us authorization to a director that their account or, you know, the bank account's closed, whatever the reason is.  
So that one will automatically go through and it will hit your bank account and it will direct debit that full amount. Then the next day it will feed back to us saying it's failed and that should automatically get picked up in the direct debit reversal. But obviously we don't know if it is working 100%, so that's where you go check the import bank statement. Same thing with AR refunds. AR refunds  
aren't part of the normal process. There's something that accounts payable processes, so that's not always going to clean through to our screen. So we need to go check if they're hours. And the easiest way is usually, well, I say usually, some of the times the accounts payable team, they're supposed to put AR refund and then a customer code in there so that way we know it's an AR refund.  
Okay. So you're checking for those things. And if you're not sure, again, just pop it into the chat. Or my easiest way is, if you have a negative amount, check a negative amount in your outstanding transaction. If it matches, then you know it belongs to you and it's a refund. Okay. Okay.  
Well, like I said, you can ask Claude.  
So now, I'm going back into my broadband settings and looking at the next day.  
So, if you're doing it every single day, you're showing me looking at the day line of your bank accounts. Yeah, so I'll do that as a last step, so at the end, 'cause these ones will just be manual ones that your post in your assignment payment journals, and then remember, negative amounts will always be debits. OK.  
Okay, confusing, so let's hash out what part is confusing, because I don't want you to step away and then we'll be more confused. Well, because we're doing this, we're doing the last three days, because obviously we haven't done it, so normally they would only be one day, but the next set now is still one to the next day, because we haven't. Well, technically, you haven't done it for the whole month, no one's still known, so you'd go and check, but the thing is, is you shouldn't.  
It's only for the three days BankRec should be picking up anything that you're not posting anyway. So if BankRec hasn't picked up and shown you that you've missed something, then you've probably not missed anything in the last 17 days. The only issue is because you're looking after A71 and they're the ones that usually have the refunds and the bounce backs.  
We can't go three days without knowing anything for those ones. Any other bank account, like I said, bank account 47, 44, 43, we don't care about. The collection officers don't really care. There's no suspensions or anything in there. But anything in relation to A71, anything in relation to container chain, you need to be doing all your checks for those ones.  
Okay, so I'm not expecting to go back from the last month. I'm just doing from now on on the 12th. Yeah, and bankrupt, like I said, should fly with you. Have they asked you to go through bank, like post anything in your ANZ bankrupt chat?  
I don't think so.  
Yeah, another.  
Morela has given me a new name. It's Lynette. She should be like, who's that?  
Well, at least we'll be able to tie that.  
It was still somehow tagged you and then you know the last spot would be black.  
I should.  
Oh my god, this is so painful.  
Yeah.  
Amazing.  
So, who were all these people on?  
But the.  
She's like, this is a tiny bit compared to.  
These are going correct.  
All those people are not all of them. There are 16 people in there. Well, obviously, the people on our team, Alice, Allen, they are fine.  
No.  
Am I in that chat? Yeah, you are.  
I think you're muted because it's not really all.  
I think I help me do it, you know. I have no notification to that chat.  
That's fine.  
Okay, so...  
Go on the next day, you got working forward transaction.  
Is it 4 forty-six? Not forty-five. Can we read it forty-five?  
You can click on that, let's take a look.  
And then just on that amounts filter.  
Eight 170 - what is that?  
Withdrawal again, so that looks like in the company then.  
I see, so it says the IC1018 to 100A. OK, yeah, so again, don't need to look at that.  
Correct.  
This song.  
Generally, intercompanies lend quite big amounts, so you know they're not usually on loans.  
So then now we're going to go on a forty-seven.  
Yeah.  
They're generally the only bank accounts you need to check for direct debits, but you should check every bank account on the regular.  
Sorry, multitasking, Eric went up involved.  
Marketing.  
So that would literally be matched. If nothing was coming up negative, that would be it. I would just leave it. Do you see the import unmatched count is 000? So that generally will highlight, I think, correct me if I'm wrong, Ryan, that will highlight if there's something there.  
Right, that's not been reconciled or unmatched, so like you've got your own reconciled, yeah, for those first three is 0 and the unmatched is 0, but then see the one you're on now, yeah, unreconciled gives you an amount, and then so you can see, but I wouldn't take that as a thing though, because sometimes bankrupt.  
Like to put the refunds to the base.  
So, and they match it up. So, even if it says zero, go on and check, because I've had many times where they put Singapore, put the whole amount to FX exchange or bank fee. Okay. So, so I'm correct in thinking, say it was the 12th I went in, I would go in, find nothing that was zero. That's it. Zero or negative, yeah.  
Yeah, so then now we want to switch into it's gonna be something in here.  
Yep, so then scroll to the right. Let's see what that negative amount is.  
Looks like that means nothing to me. D.D. 00 could be a directive entry, could be...  
It looks like it might be open. When, what day did that come in?  
Bank account 46 could be a bounce back.  
But usually our band specs come through with a journal number. So you'll see like DD ones, or not even DD, 101 dash, and then the journal number it's in relation to. So I don't think that's one of ours, but we'll double check that in a minute.  
Well, let's ask him, do we know the reason that it was rejected?  
I would have refunded the reason that was rejected. Forward bank for that. That one, we don't have access to more information without reaching it to the bank, and we can't reach out to the bank for every single time it projects. Okay, so you can just say this is the message I got, screenshot the line.  
It was just rejected.  
What?  
The.  
Okay.  
So when you do get direct debit to come through, so it doesn't look like you've had anything come through yet, can you go look at your Nzd direct debit file to see if you've gotten any feedback from that? I know it wasn't posted, but you should have still gotten feedback from that one. So...  
Well, it's the one at the end, yeah.  
And then just review.  
Okay.  
Sorry, I meant by reviewing the creative end.  
Your file won't post yet because there's an issue with your file posting.  
So it will be the one that says 160.  
Very first one.  
OK, so nothing's come through for anything amazing. You would say last and bounces, yeah, change. So if you say anything like this, don't do nothing with it. Please raise an incident so that way someone can take a look into it. So it's raising a.  
ticket for year 365 so that way they can go to look at why the inbound file hasn't returned. So without the inbound file coming back, the journal will never post and we need the inbound file to go in and automatically post it. So we've actually been having this issue with Nzd for three, four months now and they haven't fixed it yet. So  
as soon as you do the ANZ and then supposed to come back, it should give you a file status straight away, but leave it until the day it's supposed to be processed. So yesterday it would have been processed, I would have gone in and checked if the bank had submitted it, and then if it's come back with nothing, then raise down and raise the ticket saying, hey, the inbound status hasn't come in, so which means that the inbound file hasn't come in yet.  
can you please check what's happening? And you don't need to really understand what's happening in the back end, but what we found with AU is for some reason, the inbound file for the Nzd one is coming in with the AU one, and then it's sitting in the AU folder and not getting processed because it's a different file format.  
And I don't, I think they said they had a fix for this, but really not, because it's missing again. So, this one's just, there is already existing ticket, so don't raise a new ticket for an issue we already have. If you're not sure, just in the resident chat, hi, have this issue, is there already a ticket? We can then give you the ticket so you can add to that ticket.  
If it's a brand new issue, raise a new ticket. Okay. So I'm putting it in the chat and I've got the ticket. Yeah, but it's not in Cargowise.  
Can you send her the link for that?  
Is your phone? Ohh, OK, it's 'cause of the day three-five, the project for that one.  
Actually, this one, save the form, she's going to send you the link. I will get you the Nzd actual ticket.  
because you actually just need to add to that ticket.  
Tas, you stay.  
You.  
So the ticket number is 17617. Wait, sorry.  
Do I just put it, please, and then do I just put it in that box and say already raised this is the ticket? This is the new one. I just wanted you to save that one. So if you have new issues, this is where you are going to submit your ticket. And when you do your first ticket, we can walk through what you need to fill out for it. How do I find an existing ticket? So I'm going to send you the link for that, but just put down 17617 because you're probably going to have this issue.  
Every month, so this is the ticket that you're going to be adding. One 7 and six months. Yeah. I have to tiger Ashton doing those on the two. Yeah, just so he has visibility. And these are deep, this is a Dd issue. Direct double issue, yeah. That's 90% of your issues in day 365 is direct double related.  
Yeah.  
I would not favorite this.  
Yeah, just actually no need. Okay, so this is the ticket. This is how it looks for when we have tickets that are already raised. Once you submit a ticket, it will send you a link to your ticket. So then you can go in and add extra information or if you want to go in and tag people. So you won't automatically tag anyone outside of Shabnam. She's our triage for the D365 team, so it will automatically get assigned to her. She'll go in and triage it to the  
you should be looking after it. Once you get that link, so can you show what it looks like on your screen? Yeah.  
Which or which one? The e-mail for the link to this, yeah.  
I had to go.  
This.  
Yeah, so you get a link directly to the ticket that you just raised, and then you can go and view it and it will look like this. So then it will say that, you know, it's been signed to Shabnam, and then it will say that, well, it doesn't say that you raised it, but it just tells you when you raised that ticket, and then if you scroll down, you can see...  
what's been worked on in that ticket if you wanted to update it. But you don't need to read any of that because we're just going to add that we've got another issue with that. So you're going to go in and attach your comments. You can attach a screenshot directly in your comment or you can attach it as an image. I'm lazy. I'm just going to add it into the comment, a screenshot of how there's no inbound status.  
Yeah.  
So not in the customer payment, in the creative center. Yeah.  
So you have to go back in, yeah.  
So you can just do a screenshot, make sure it includes a journal number so they know which journal to go into. So I just usually screenshot the whole screen, because then it tells them which entity you're in, which journal number is in, and they can see the last new run size hasn't come in.  
Sorry, I'm going to. See, we're still. Every time we're in this room. Honestly, there is something about this room that mine is always the same.  
So just Nzd, so what you can basically write is the Nzd file has not come back with the inbound file. Can you please take a look at what's happened?  
And then in your comment, someone's going to say it, you need to tag.  
Shabnam, Brandon, myself. Anything that's receding or directive or related, always tag me in the ticket, so that way I can take a look and see if there's anything required from our team to actioner. When you're doing tickets, try to provide as much context as possible, as well as providing screenshots if you can.  
Otherwise, you're just going to, they're just going to see a ticket and be like, I don't know what you're talking about. So contacts, legit entities in, information of how you got to that point, if you can include it. Obviously, this isn't a brand new ticket. This is an existing ticket, so you won't have to provide contacts. But if you're raising a new ticket, as much information as possible. So they're not constantly going.  
question these questions like because they don't know what we're talking about. So if you just go, this isn't working in a screenshot, they're like, what does that mean? Okay. Is that the right Brandon? Yeah.  
Okay, so then once they fix whatever the issue is, your New Zealand file will automatically submit. But you just need to be tracking if those are submitting or not. So it can't be me checking in and going, hey guys, this hasn't submitted. You're responsible for your ledgers. You need to make sure you're checking that these files are getting submitted. And if they're not raising a ticket or going back into a ticket, but it's an existing issue,  
and following up to get them posted since possible. So as you saw in the meeting, when are we going to get it posted? Are you going to get that result today? Mainly because it impacts A71. They and they're having the meeting tomorrow, so they want to get all of this received and fixed. So anything director related, which you would have seen with the DD approval chat, you're just going to have to chase.  
Hi Chris, please approve. If you notice after a couple of hours, the file still not approved. Tag them again. Hi, Chris, who was already that hasn't done their approval. So did we go through how to view who's approved to file or not? Yep. So then you can say Arash has done his approval, still waiting on Chris. So then in the DD approval chat, at Chris, still waiting for you to approve it.  
So, this is going to need approved again. No, no, I was going to say this once it's been approved, we just need them to fix the inbound file. So, once they clear that inbound file back in, it should then automatically post. But for your direct debit journals, because you're responsible for end-to-end, they put it back on us, even if it's up to the approvers to approve it, we need to test to make sure we get some of the concerns.  
Amazing, OK.  
Is there something we need to cover for you?  
I forgot there was something, there was the Sgd one that was rejected, which we're waiting for. Yeah, we can't jump in the end for one.  
Laura comes back to us about that one, but she did message me and it has to do with the mandate, so I need to.  
South Africa is gone, is it?  
Thank you, Mister Man, too.  
Yeah.  
So when you say that it all needs received today, because that's when the direct debit is going to be taken, correct? So, so your direct debit file should be automated. So, the one good thing, well, not the one, there's a few good things, but the one good thing about day 365 is that you're not having to manually receive the direct debits. We used to have to, one by one, receive all of those direct debits.  
The good thing is, is once you do that file upload, once we get the inbound file and it's accepted, it will automatically post. So what you saw with Singapore, where anything that's accepted, it will post all of those lines, anything that's rejected will stay sitting in the file for you to either cancel and then make the customer pay by EFT or reprocess that to then get submitted as an ad hoc.  
Okay. My one was Hong Kong had an error, but then Cynthia ended up doing Hong Kong for me. That one has an existing ticket. Do you know how to use the searching for the Azure board? I don't even know how to say that word. Azure.  
So just type in HKDD and then on that ticket say this is still not working.  
So, Cynthia did it in the end. She, yeah, even if we manually process it, we don't actually want to be processing anything outside of the 365. So, she's gone into the bank and physically processed it. We want to process it in Dynamics. Okay. Yeah. Sorry, because you said something this morning that I needed to do something prior to today.  
But that was just checking that the is everything is that is that correct? I don't know, I said if you apart from like emails that you sent more like the normal receipt and for your today you will notice that you have a lot of transactions, right? OK, yeah, so that's because.  
Like I said, on the 14th or whatever the next business day is, most of your customers are going to pay, it's going to be a business day, not just in A71, almost all of your ledges have a due date of the 14th. So today's going to be a very busy day. Your priority is always A71, unless it's a key date, then it's whatever that ledger is that you're looking after is key day. So it's.  
Who use only container chain? Yeah, container chain every other day, A71 comes first, then everything else after that. So, if you had another day like today, once you finish A71 container chain, then every other lecture. OK, super question and going key dates.  
How do we know what they are in that flow? Your collection officer should tag you in your key dates. So you should only have ContainerChain later, which I think is twice a month. And I think you've been added to those ones.  
Sure, you, when you, when you, when it is, they'll tag you in it, so it's in the chat. No, it's a calendar. I've asked collection officers to include you in a calendar invite, so that way then, you know, if they don't look into 9:00, then they're like, "Hey, have you received this ledger? How would I know? Is that what the CCMY thing is?  
I was like, what the hell is this? It's a key day, so it's the type of reminder that's going out. What's it called? C.C.? Her ones. It was yesterday. So C.C. means container chain. Yep. And then I, no, but you're tagging all of them. The reason every receiving officer is tagging all of them is if.  
a receiving officer is away, and you're doing, say for example, Amy is away this week or next week, and then you're doing her receiving for her, you need to be aware of the key dates that she has in her ledger. So whenever a collection officer tags you, they should tag every one you're receiving, because  
Unlike in Collections, where if someone's off, no one has to say work, we can't afford to have someone not receiving the ledgers for a particular day. Okay, so when this reminder comes up in my calendar, which is on the CCMY Malaysia, on the 23rd. See, I don't have any of these. Yeah, because I sent them out like a month ago.  
and you want to hear when I sent them out. So I'm going to add you into all of them.  
Is that basically just telling me to do this first? Oh, that's all it is. Yeah. Oh, okay. Well, well, that is is today do that first, but the good thing about Malaysia is you have like 5 transactions. Literally, yeah. So don't ask Lynne, Amy, how many she has.  
That's so funny. So I saw that coming up and I was like, I don't even know what that is. Yeah. Not on my radar.  
And so, the only things I think that we had was, I just have a chat and I said, Cynthia did Hong Kong for me, so it was just South Africa that left, and then we said, might add you to a meeting later, I can show you.  
Oh, ended up just fixing it. Yeah, so then I didn't do anything with any of them. So I think the only direct I actually did was Sgd and UK. Yeah.  
So for South Africa, it literally was just the offset accounts missing, and then there was an issue with the configuration on the name length, but we can't fix that. So what I've asked for, I don't know if it's going to work, so we'll find out in the next couple of days, and I need you to keep an eye out.  
is that we changed that the name length only be a warning and not not allow you to submit the file. So we've sent that through. If it doesn't work, you'll see it bounce back. Actually, you're going to see it bounce back anyway, which I just whatever you want, because something was missing from the file that needed to be submitted. It was a source code.  
and because it was missing, that direct code was going to fail anyway. So it's not even going to fail because of the bad length that we're going to work, trying to work around, it's going to fail because it's missing a key part of that file format. So once that bounce back comes through, we'll need to just submit again and ask Chris and Arash to approve that. And then hopefully that would submit in.  
Though the name is too long. So the Citibank has said that they can't accept names that are more than 35 characters. Okay. So we have an issue with any customer that has a really long name. Wonderful. And for Sgd then when Laura comes back. That one's an issue I have to speak to with the bank. So I don't know when that one will be able to be submitted.  
Yes, so I'll let you know once you can process that. As of now, I don't need to. You can just pretend it's not your problem. It's my problem now. Yeah. Perfect. I think that was... Well, you can jump off if you want to, because we're going to go through her. No problem. Always a pleasure, ladies.  
Payment time. Do you wanna keep recording or do you wanna?  
Yeah, see you later. Bye.  
I am lucky I have been invited to like a million Stripe things.  
Who invited you to what, Cynthia?  
to a lot of Stripe. We'll be doing a session on Stripe, which will also record for you. It's because in Cynthia's absence, you will have to receive her ledgers and so just how to use all of that stuff.  
So, for long, it is not.  
And then we're doing the CC strip.  
Okay, so that's the do you want to get through your stuff first and we'll do a copy paste at the end because that's going to be a big chunk. This is going to be a big chunk.  
Do you want to do this first then, and then potentially, yeah, after lunch, because if not, well, some of your, if it's also, we need to post them as soon as possible. OK, then we can do this one after lunch. OK.  
And.  
Okay.  
Um...  
I don't know about this, so maybe this one's been cool. Oh, yeah. Yeah. So you've got one, right? Yes, that's been cleared off. So you don't need to touch those ones. Anything that's red so that. So that one's unsettled, but matched. It could be.  
the direct debit method issue that we discussed. Okay. So remember, when you delete the direct debit method, it's going to unlink it, but you've already posted your journal, and I can go in and match it off, which is why it's right now. So when direct debit, sorry, when the bank record matches it off.  
Will it then disappear from here or no? It'll just stay in there forever. Forever. Yeah.  
So, why can I only see?  
Once from like the 9th, like the 9th, because you're filtering.  
So you've got...  
Well, usually you can say everything.  
Not sure. OK, so.  
The top three are fine, they're matched; this one's an...  
It doesn't just got nothing.  
It's always for me.  
columns for the last one, and then the two after that in there are green, so they're fine. So then you can, you know what you can do? You can move that to the very beginning and before you export it out, so that way you can see the colours instead of shifting, just delete that first column when you're exporting into your spreadsheet.  
Okay.  
That way, you know, I would just scroll over your time and then you can just click settle.  
So, this one, and this one is...  
It's a really helpful customer. Yeah, because this I think this was the thing like the ones with this where they give no detail whatsoever. So, Oscar Payment is literally just an instant payment from the bank. Yeah. It says nothing, no information. Can you look at import customer sometimes in the import customer number there?  
is occasionally a name, but I can say there's nothing there either. So this is where we look at amounts. So do you have your open invoice listing?  
Oh, she's still strange. It's right, like Lynne said, it seems to be a common aspect in this room.  
And.  
And that was the problem.  
Amazing. So you've got, we've narrowed it down to three customers. Now what you want to go look at is your history to see which of these three customers have that exact narrative of OSCO.  
It just sounds like.  
Boots.  
Play.  
It's going to be easier.  
Switch, this is it.  
Yeah, because this is pretty, um, yeah, pretty common.  
Oh, my favorite thing is when...  
So it's not that one.  
So we got to hold a second.  
And there is our school. Yeah, click them, but a couple.  
But the do 10 added a little bit of information at the end. Yeah. And things like with that, would I be okay just to like assume?  
No, never, um, so, and then we'll check the third one.  
And then just, I'd be like to Laura, hi, this customer paid, we have these three customers that came in with this amount. Can you check to see which one it is? Yeah, data dumps, Qube voice has to be there. So it might be that second customer, but we're not gonna make assumptions that it is that second customer. In your comment to Laura, it would be like...  
Hi, Laura. I think it might be one of these three customers, just because this is that man that matches. Can you reach out and confirm? Well, we should also check for a meet. Yeah, okay. Do you want to check if your invoices are opening now?  
Let's hope so.  
No, OK, so just...  
On the do you try searching that amount?  
Did you end up linking Claude to your Microsoft 365?  
I look at that, Qube did pay a 405, but that was back in October.  
Yeah, I'm not sure.  
And.  
I don't know if it's linked and I don't have access to all the things it was asking for, but click on your name.  
No.  
Settings.  
Connectors.  
Microsoft 365 Instinct, you're connected.  
So you can go and get it to go through the inbox to find limits.  
For you.  
So, are you on this one?  
Sorry, like the desktop version of Claude. Yeah, so you just go, hi, can you please go through my remittances and see if you can find a remittance for this payment made on this day. And then do a screenshot.  
Hi, can you please get to my?  
Ohh, you probably need to be specific and say, reminisces sitting in the A.R. ANZ folders in inbox.  
It.  
Then put a screenshot in, and it will they will find it off that, yeah.  
If there is anything to find, yeah, we'll find it also.  
Yeah.  
Yeah, I have to.  
You saw how specific I was, buying Payment and then both.  
So let it do that, it's going to probably take a while, and then we can go through your next ones. So you get like a \$500 credit, so use it, use all of it if you can. For anything that you're finding difficulty finding, like things like this, get it to go search for you. Like if you find, for example, container chain where it's split across 5 payments,  
Can you see if there's your evidence or can you please try to find it? Or you can say, I could allocate to these if you can find your evidence that matches what you suggested. So that way you've got confirmation that we are allocating the funds as correct. Okay, so then once that one's fixed, these two are green so we can forget about that and then I can just after the day filter on.  
The days that all.  
So, have you done the 16th yet, or we're just going through your issues? We're just going through the issues. I have gone through some of the rest I was meant for.  
Twenty-nine also, they're all green, so that's OK.  
Sdn.  
Thankful, through as well on the issue.  
But.  
Well, I know the system didn't do this, so. Yeah, no, I did not. I was trying to. Did you ask Claude? I did not ask Claude. Ask Claude, say these two customers are paid for by this one customer.  
Can you please tell me, or you can just highlight if you've got your extra check from the selected, please tell me which invoices are paid for this value. OK, I did go through the like the two accounts I've been used historically and outstanding, so then see.  
all the ones on the account were just these ones then but I just post the difference.  
Usually they pay the exact, but yes, if there's a difference, then just go to account. I would not even match it at all if there's a difference. Unless you've got a remittance, do you know what's being paid to those ones? Why not be? It might be an invoice that they probably already paid. And to be honest with you, this is a smart threat one, and this is that issue that we had before.  
whether the collection officer is going in and matching payments whatever she feels like. So I wouldn't even post this because knowing what's happening in this ledger or for these customers, these smart freight customers, you're going to just be making even more of a mess. So I wouldn't even allocate it if...  
Claude can't provide you with an option, leave it unposted. OK, well, the other thing was, so when they usually send a remit though, when you say an unposted, do you mean not even posted at all? Just go out with the whole thing. Sorry, unmatched, unmatched. But then the other question of that was, say this table accounts like, for instance, here, this Victor has.  
Yep, so you still post it to the parent account. The parent, and how do you know which one's the parent? BT Freight Express is the parent. Okay. Yeah, so the company that pays on the ledger is usually the parent.  
So, VT Freight Express and other answers Victoria Tas, right? VT Freight Express is the one that's making a payment for both of those invoices. So, VT free mail is the parent. Yeah, but go by their label name, because they the customer code is just our personal reference, whatever.  
is who you're going to pay. There will be some confusion. So say, for example, you say Aramax and Aramax has an office in almost every like suburb. Yeah. So you're not going to know. Sometimes it does say like New South Wales or it will say Brisbane or say like Byron Bay. So then you'll know exactly who's paid. But sometimes, you know, New South Wales can pay for everything in New South Wales one day, the next month.  
they might just pay for one of them. So the good thing is most of those companies do send remits. They're generally trained pretty well. The clients are VT Freight and Tas, they generally will send a remit. And this is how you're going to know that there's probably misallocation. They probably paid for an invoice and the person who does the sender has done whatever they felt like.  
Okay.  
And then that case that I'm supposed to be. I'm not going to go in and fix someone else's, they're not going to do the right thing. But the issue I have with this is this causes more issues for us because then it comes up and then it doesn't clear when it should automatically clear because someone's doing the incorrect thing on their end. Yeah. So that's why I brought it up. I think you were in the meeting where I was like, yeah, because it was.  
As I'm training Amy, I have noticed that people are matching to invoices incorrectly, and they shouldn't be, and we should be confirming with the customers, because similar to us, we shouldn't be allocating funds with our customer confirmation, unless it's like one invoice and one payment and it's exact. OK, you're assuming that they're paying the exact thing, and 99% of the time.  
You can generate that they're paying everything, but if it doesn't match, don't make assumptions.  
So say it did just have like a generic, say the name was VT Freed and all of the things were VT Freed, New South Wales, Melbourne, like then what would I do? Who would I post it to?  
Hope you feel like it's not your problem. So we used to have parent-child set up in Cargowise. You knew exactly who the parent was. We didn't have that functionality in D365. It doesn't matter who you post it on because if you duplicate the screen, I'm going to show you.  
It's not like the team can't see it. So they can look at your spreadsheet, we've highlighted it red so they know that it's posted not matched, but they don't look at it. I already know they don't look at the spreadsheet. What they can do is, can you click home, because I don't think I've got a new to save this, because you don't technically need this screen. This is for collection officers. Go to customer credit and collections on the dashboard.  
I wonder if you go all the way down.  
I want you to click Open Payment Journals.  
And this is every journal that does not match to an invoice. So when you post it to account, it's going to show the collection officer where it's posted and not to account. So then they go through that and they're like, oh, VT freight, well, I'll need to transfer between, you know, X, Y, and Z. So we're not having, yeah. So really the parent child isn't that big of an issue because then they can say you posted it to this customer.  
if they know their customers, which they should, they're like, I can sit between these two or these three. So it's not our responsibility if the customers don't provide remittance to make sure it's allocated to the correct account. The collection officer should be communicating to the customer that they need to provide the remittance so we can allocate it correctly. Without that,  
like, you know, we're just going to be making assumptions. You'll see that in my fake mail for AUI if you've been receiving that one.  
you'll get mainfreight that's paying for seven customers. They'll have half of them paying the same invoice. How do you know which one they're paying? We can't make assumptions. We wait for a remit. Okay, okay, that's fine. So, no remit, we were just going to the account. Okay, that's fine.  
I can't even remember the issue with this one was. I presume and I'll just post that to the, I think that would go. It's different at the top. I can say 69, 17, so that's why you're unable to post it. So then again, I would just post that to the paragraph. Is there an invoice for 69? Because usually Race will have a lot of invoices outstanding.  
No, there was not. Oh, sorry, no, I remember now.  
So...  
It matched perfectly if we added this invoice here with this, the 36133 invoice. But, and then it also says settlement 0 so nothing's been matched to it. But then when you click on it, it's saying all I can settle is 29216.  
I can go look at the customer account and be taking a look.  
I already know this is again the same person who's BTF, right? She's probably allocated funds to it. OK, so...  
Can you screenshot it and send it to Arash, please?  
So this is my big thing is like you probably spent 5 minutes on this.  
when this should be a 30 second problem. And now imagine when we get all of our countries across to D365 and you're spending 5 minutes on every transaction and you have 200 transactions a day to do, you don't have time to do that because you've got other stuff to do. You've got your emails, you've got stuff that comes through to action, you've got bank rep, you've got direct debit, you've got adequate payments.  
Okay, so...  
15th of the 10th, 31st of the 10th, which invoice were you applying it to?  
Five 705 as well, it's showing that the full value of the invoice is there.  
Yeah, and then, but then the balance was weird here, like I don't, I don't really get what's going on. Can you click reset months?  
Ooi.  
So nothing's settled against it. I don't know why it's not showing you the full value of the account. Okay.  
Actually, you know what? Click on it again, view settlements.  
Can you review history?  
No, she hasn't gotten much to it before.  
OK, click OK.  
Go back to, and where is this? What like it should have matched it off automatically? It doesn't do that. The system won't do that unless someone's matched it off. Go back into your managed credit and collections.  
I'm sorry, not customer segment details.  
Delete that line in render it again.  
I can see it's already been marked somewhere. Yeah, delete the record.  
Okay, do it again.  
Okay, type in the amount.  
That's your name, too.  
I know what's happened. She's probably got a journal where she's transferring the balances across and that's why it's sitting incorrectly. And it's probably an unposted journal. I'll have to go take a look and see if Pramila has an open journal sitting there where she hasn't completed it. So what can happen is if someone's pulled it into a journal and they haven't finished posting it,  
it's not going to allow you to use that balance. Correct. So I think that's probably what's happened. So only time a balance wouldn't be showing is if it's pulled into a journal and you're not going to see that because it's not posted anymore. So once it's supposed to be able to view it, but that's probably what's happened. So then just scroll down.  
So I'm just posting to account again. I post the whole amount to account. This sounds like a whole problem. And it is...  
You can also click just click remainder on account.  
Yeah, I know, yeah.  
Yeah, yeah.  
Yeah. Yeah, it's popped it down the bottom. Can you say? Yeah, I just didn't know if you'd want us to match a partial payment so that you don't mind. Like, to be honest, I would rather leave it unmatched and let them go fix it, but the customer has indicated what they paid. But again, I'd screenshot and be like, what's happening here? So I need to go find out what's done and why it's not pulling through. Send it to me.  
Rush's favorite things is when I'm trying to pick one, this happening screenshots.  
Okay, so.  
OK, and.  
So for any of those, just post it to account. It's not your problem if the receiving officer has done the incorrect thing. Just post it to account. And if you get pulled up by Arash, just make sure you have your notes in your comment section about why we did what you did. Did it because it was partially settled on another invoice could only allocate funds.  
this amount to the invoice, left the rest on account. So it's not just so that way you know what happened in future. It's also to back yourself up with a rush. I'm ever asked why. Because remember our goal is that we match everything 100% every single day. So if we don't, what's the reason why we're doing it?  
And...  
Not good, I can't remember what the problem that one was. Well, I can see there's a hundred other difference, so it's probably the same thing that you had with the other one.  
And it's making forty-three, so it's...  
Like 3 is one.  
I'll double check the history of that one just to make sure that I haven't missed anything, but if not, I'm just posting the remainder to the efad.  
Yep, okay.  
Um, do I have a new issue? I think it's okay.  
If I do, I'll grab you today. And then the other one was more just like the emails, because there was some emails I wasn't sure of, but... We can go through it now before you go to lunch. You've got 14 minutes.  
Um...  
thing is because I haven't been thinking in a while ago, actually. It was more like, well, it's so with the inbox, I'm only putting a category on it if it's remittance or everything. Well, we only touch remittance. So remember, everything else is trash, but you just need to make sure if anything's sent to us and not sent to someone else, and it's like,  
Say for example, sometimes we get stuff for AP. Don't just trash it because AP might not have been looked in, forward it to AP, then archive it. Yeah, so it's assessing what is being asked and then seeing if anyone else has been looked in. If the correct department's been looked in, you can just archive it. If the correct department hasn't been looked in, forward it to the correct department so they can action it.  
Okay, so the instructions are going to come in, and then what about like the ones that like the ad hoc ones? Do I categorize this? There's a category called ad hoc. So you can see, send this country to find some because Laura had told her she had sent some through, direct debit or credit card. That's what you target us. That's what DD, that's what the ad hoc ones are.  
Yeah, so if you see one, then you can see if you click on it.  
It says Heartland CC. Those are ones where the team is asking us to process an ad hoc. I have asked them to write ad hoc, so that way we know it's an ad hoc one. But any of those will come through saying, and then if you read the e-mail.  
Probably know Cynthia was called Deanna to be on that e-mail.  
So, she goes, "Hi, Cynthia, can you please process payment form? Don't delete those ones." Yeah, I've seen a few questions here. She addresses it to Cynthia and says, "Cynthia processing payment. I want to do D.C.T. for now, just because obviously the inbox is a bit of a mess. Yeah, we don't want these remiss because...  
Like a somebody will get very upset if we miss any of these. Okay. So nobody's going to be putting anything like into this inbox asking me to do anything or will? Well, they will because you do AU. So you're in charge of AU ad hoc. Okay. So you will need to look for it once. But once you go through and categorize and point that up, you'll see that as you're going. Yes. So anything AU and Nzd.  
bank account, so any DDs you process CCs, just categorize it and ask Cynthia to go to process it. Okay. She knows she processes CCs anyway. So just in case, just be like, hi, Cynthia, I've done the categories. I will action the DD ones, but there's a couple of AUCCs if you can process when you're doing your.  
Okay.  
Okay, then. Is there any that you want to go through now in particular? No, I can't see in my head. It was more, it was more just like that, like the ones that weren't written, I was like, I was still categorized and then just based on, like, you will see, like, I can see, like, all the ones with Laura. Can you please reprocess that one?  
I want to direct of it. You can even see it says ACH ad hoc. ACH ad hoc, that one is straight away US. So I don't know if you remember, ACH is a US form of EST. So you can just right click CCDD on the one. So any ones that you can easily categorize, just go in and Google categorize. Any where you find that you're going to have to spend some time investigating.  
Leave it to the end that way you can smash through all the ones as fast as possible. So let's scroll to the top.  
And we can just quickly go through some, because, like, even at 900 max, that would take me as four to five minutes to categorize, so we can go, so see this Hsbc India, don't do that, it's not for us, so you can just literally click this one, that one's already categorized.  
Ohh, the Hsbc India. Yeah, delete. Do you click delete? Why would delete that one? Because it's not a new voice or advance. OK, so this one, Jeff Chong, that's Matchbox Singapore.  
Okay.  
I don't know the good philosophy on my head. That one will be Hsbc. Sgd 7.  
Next one, that is Western Australia, New Zealand, A71, UA7.  
OK, and the reason is, is because Maree sent it. Maree gets all remittances for A71. So if you see Maree sending you anything, no, 99% of the time it's an A71. It's very rare that she sends you one that didn't want it to A71. OK, so this one, so I'll leave this one for later. If you're not going to recognise this one straight away without having to open the invoice, leave it for later.  
Next one already. This is going to be DDC, this one right? Yes. Next one will be to A71. But you just don't know which A71, but as it says provided limited. Private limited is only in Australia, I think. So you're going to do A71, you are one. Okay. Can you kind of say that?  
Yeah, I mean, to be fair, I mean, most of them are have been understandable. Next, the sealer one, you can archive. It's about trading hours, don't care. Delete. Remittance advice. Again, this one, like if you're not going to, if you need to open it and those that you want to leave it to later. Laura, it's remittance from Laura. She looks after everything. But I know straight away.  
Um, it's a direct debit balance back, and this is USA, so that's a new one, UA2. OK.  
You know why? This is like one of the things that are confused as well, because obviously we've got we've got A71U01, which is AUD, but it can also be USD. There's like 5 customers that are USD. Oh, okay. Yeah, so it's not a big deal.  
you look after that ledger anyway and just look for it. You'll start recognizing your customers. It's literally 5 customers. If you look at the, because I know it's a little bit confusing at the moment because you've also got Intrade customers paying into it. But if you look at the ones that don't say Intercompany or Intrade next to it, you've got like a handful of customers. So technically all the ones that say Australia and then USD.  
I should just put it to USDA. No. I mean, you will too. No. We have USDA in multiple ledges. You have USDA for Singapore, USDA for Hong Kong, USDA for UK, USDA for Australia, USDA for US. So how do you know that this one's yours too? Because it's a direct debit. Direct debits for USDA. We only do for USDA. Oh, only USDA. OK, so that.  
Okay.  
So this is Nzd in that NKL.  
So.  
I would 90% assume it's A71 because A71 payment date was due yesterday. You can just click the open up.  
Oh, look at that, it's fixed. Told ya. I speak from experience. A71. There you go, straight away. Okay, yeah, that was another thing. So I've been checking that. But some of them are still you will one, but then the invoices are one-on-one A, is that right? All of them will be 101 A, because that's alleged it's in D365. Yeah.  
But remember in 101A, there is multiple products now. For A71, that will be purely core customers. Okay. Okay.  
So that is... I'll explain it properly later. I don't want to ever warn you with the different types of invoices we have, because some invoices are generated in Cargowise, the system, which you don't use, and then some of them are generated in D365. That's where you know the difference between what is what, but then also on the product in the description, it will say...  
What it is, so smart rate, you know, match box, the different types of products it is, and that's actually in the description of the invoice. Okay, but I wouldn't expect you for at least six months to remember what each one is. Yep, but again, yep, so you just go through, and my quick thing is quicker, so Costella.  
Within that one.  
We can do a couple together because we've got like 6 minutes. So, Chrystalla, is there a minutes attached?  
Well, nothing attached, and there's no screenshot, but wait.  
It useless.  
Okay, so there's an attachment. We know it's for Australia that says Pty.  
One to one, yeah. So, like year one, yeah. So, almost everything's gonna be in year one at this point, to be honest, because we've asked all your customers to pay into bank account 45. So, I would just put anything that's AUD Australia, unless it says BSM, unless it says Matchbox Australia, they're the only entities outside that.  
ink sitting in a different ledger is the only ones that, you know, I wouldn't automatically put into UO1. This one, USD, straight away UO2.  
OK, I also know, because it says the customers in New York, so it says from Pham. OK, see how it says New York.  
York Street, sorry.  
Ohh, that was the answer, so that you want? Nope, nope, let's check if you score on the right-hand side.  
Sorry, there was a bank account. If you scroll up. Okay, 7159. Okay, that's your 29 bank account.  
Not what to remember.  
What's that? Bank account 29? 100029. You've been receiving apps every day.  
So, that is, you want it, yes, but it takes, oh, OK, but I want it, OK, yeah.  
Okay, so Hsbc.  
Ohh.  
So it should be this one.  
I was trying not to confuse everyone by making a Hsbc 101A, but it's really up to you which one you want to use. It's not WBC because this bank account is in Hsbc. So you can use Hsbc 101A, but some people started using it also for Matchbox because that's in 101A. And they also started using it, but they're completely different bank accounts. So as long as you know, and this is your categories, that  
Hsbc 101A is your bank account, then you.  
Ray.  
See, there might be something I've got wrong along. It's fine. Expectation. If someone, who is, if anyone else is sitting in the folder, just have told them to public unmute their box. And then that way, or they can message you, or you can say it and be like, oh, I've categorized this one, why is it still in here? And just take a double check.  
So, most likely, this is gonna be from A71, it's just hitting into it.  
But you can see it says proprietary limited, so I know straight away Australia. Yeah. Yeah. So it's like not even going in and opening their admit. You start recognizing it. I see Maree, I see Laura, I know that they're going to be sending me a 71 stuff. It's just them figuring out the company that's paying. Yeah. And this sounds really absolutely 92.  
So the time when you're going to start being able to smash these out in a couple minutes. The reason I prefer old Outlook is because as soon as I categorized it, I moved it down.  
Yeah. So maybe change it from by date to by category and see if it starts moving it so that way.  
That's weird. Can you do it the other way? See that A to Z? Yeah, there you go. So then your none is at the top and you're just going through from the top and hopefully it moves it. ACH, not always, because look at the company it's coming from.  
Scroll down: Supplier WiseTech Global Inc. is not WiseTech Australia, you are too.  
I didn't, I didn't think there was a year in Australia. I went to Miss Australia.  
WiseTech Global Australia USA is different to WiseTech Global USA Inc.  
Ohh, okay, so sorry, I need to just rush and shoot it to make some sense.  
We did touch base on this, because I know you got a little bit confused about categorizing something to Y Stick US Inc., because there was a company called Y Stick US Inc. Yeah, so, yes, because I thought it was because it was ANZ H. Global Australia proprietor will always be on those invoices. That's the legal entity.  
billing those US customers in UA2. These customers, so Trinium, Depot, Cargowise, Peer Bridge, US Inc., Embassy Canada, USP, they're all currently sitting under WiseTech US Inc. So similar to if you go to your ANZ one.  
All of these customers, CM, Microsoft, Smart Frame, they're all sitting now under WiseTech Global Australia. Okay. Yeah. So even though they have different names, they're all sitting under one legal entity. They're just the original customers that we bought.  
Okay.  
So...  
This one, WiseTech Global Inc.  
It's easy here, but you think you will want not? It's not, no, it's you want to. It's not you want to, it's one of the other U.S. Entities. Ohh, OK, 'cause it's not Western Australia at all.  
Just go back into it and you'll see the invoice number.  
because there was an invoice number there. One 813. So I know where that invoice number number is sitting. That's for bloom. Bloom is sitting at that number set. So you can categorize that as a bloom.  
Which is new?  
Safe about only.  
How would I know that that was that invoice?  
So once you start memorizing the sequencing, but you can pop it in the, so you know that daily receiving spreadsheet. If you find additional things helpful, so you know how someone's put in like in the monthly, the invoices start with three. You can say the invoices start with one at the moment and are four digits.  
And that can be your little reference that you're checking. When you say US, how do I recognize this US? So for example, in Mbasay, it's going to be 5 digits starting with two. So then you're going to know that it's Mbasay. So just anything that you find under support for yourself to start recognizing, so you're not having to like dig deeper.  
It will help you.  
Okay, so just work your way through it on this. Sometimes you'll see, like, send just, you'll get like 15 emails at the same time. You select the whole 15 for suggest popped across, and then that's automatically 15 done in 10 seconds. If you see ones that say wife in Australia, and you see multiple that say wife in Australia, you know, Australia.  
Select them all with the control button, select, select, select, like the category straight away. So, you're going to reach a point where it's a first and then you're going to start recognizing it, but you just continue doing it every day. And if you're not getting to it, please reach out to her, because obviously there's direct debits and I got pinged going, there's all these missing direct debits. I haven't impressed what happened. Then I switched her like, since then she was like, I don't know what's happening in the box, I can't find anything.  
Yeah, OK, that's fine.  
After lunch, we're going to go through the copy paste thing.  
And then after that, A71 is a priority or the inbox is a priority. A71 is sending you on that report now. Yeah, and then the inbox, yes, I'll schedule that. Yeah, because outside of A71, you gotta receive content 10 as well, because we've got a key date tomorrow, so you don't know if you're doing two days before 10 A.m. tomorrow. OK, so A71.  
Then container chain, then do the inbox, then if you have time, the rest of your receiving, probably not, but then tomorrow, container chain, then A71, inbox, and go and finish your receiving. OK, OK, we can do that.  
And then, you know, like I said, call out to the rest of the team and be like, hey, am I just jumping in so I can get through it? Yes. And just be like, I'm going to do, you know, the ones that came in first, can someone go work through the latest ones that have come through? Just go through like a couple of 100. Yeah. Okay. And then just to help you just get it down initially. So the only thing is if we're not staying on 12, we'll put it.  
Explodes, as you can see, and the main reason it exploded is because most of our customers stayed on the 14th, so it's OK. OK, thank you. All good.  
Why did the door open? Yeah, I mean, I exit.

Maria Pabalan** stopped transcription
