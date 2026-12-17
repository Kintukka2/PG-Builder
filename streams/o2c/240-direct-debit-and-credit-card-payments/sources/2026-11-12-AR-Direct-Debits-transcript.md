**AR Direct Debits-20261112_104225-Meeting Recording**

November 12, 2026, 11:42PM

1h 30m 25s

Maria Pabalan** started transcription

SYD 25B L1-08** 0:05  
Amazing. Okay, so we have direct debit runs mainly for the main business. We do have direct debits across other entities like US, where we do similar style payments of what we do now. And then we have entities where we do credit card payments. So we use platforms like Stripe or BPay.  
or what else do we use? Heartland or we use Worldpay. So every time we acquire a business, we take on board their payment platforms that they use and until they get integrated into WiseTech, we don't really get rid of it or transition it into WiseTech. The whole goal with DA365 is that way we only have one operating system.  
Currently, with credit cards, we don't yet process it in day 365. That's a work in progress. We're working on getting that there, hopefully in the next couple of months. But at the moment, the only thing that's in day 365 is anything that's transitioned across. We do those companies direct debits in the system. So at the moment for you, it means all of A71.  
Also under A71, you have, I think, Smart Freight that you do direct debits for, and then Impex, which you don't do direct debits for, but you run the credit card listing for that company. And then you also run the credit card listing for New Zealand and Australia. Okay. Okay. So those ones, what we'll do is we'll work through the direct debits first.  
to get a couple of practices of those and how that works. And then we'll work through doing the rest. You have the daily receiving spreadsheet, so do you still reference that?  
Did you see the spreadsheet?  
Ohh, yeah.  
Eft.  
Okay, so yeah, on the first page, some of those have been compiled into one, but WiseTech Australia A71, UO1, you'll see that it's broken down into three separate.  
direct debits for 8071 UO1. That's because we used to process three different direct debits. Now we've combined two of them into one date and then we have another date that we do at month end and you do it for UO1 and UO7. So you'll see, because that's the region that you look after, is UO1.  
It's got three sets of direct debits. Two you can see is processed on the 14th and then the line 4 is processed on the 1st. Then you go to line 9 and you see US 7 which is New Zealand and that has one batch that's processed or two batches that's processed on the 14th and then the maintenance invoices which have also processed on the 1st.  
So now that two of them are combined and you're not doing separate files, in D365 is great because we don't have to run separate reports. Just building the report used to take 5 hours to be able to run the direct debits before we then went into different payment platforms and we had to manually type in the amount for every single customer. All right, okay. Yeah, so this system that you're going to see is so much better than what...  
what it used to be. If there was any benefit to D365, it was the fact that the direct debit process is now a lot less manual across the board and we don't have manual reports, we're not relying on other people, there's no manipulation of data. It's literally as long as the collection officer maintains the direct debit records correctly in the system.  
The right customers will always get direct debit. OK, so for you, again, you're only looking after UO1 and UO7 for A71. You also have.  
A74. A72, the customers that were on direct debit are no longer on direct debit. That's why it says no customers because the customers that were on direct debit went into liquidation. And then you should have impacts on there because that was added in, but that would be for credit cards.  
Okay. And when we say direct debits, it means both cards and direct debits are just when we automatically direct debit the customer, we have an agreement, a DDA or a CCA form with the customer to direct debit them at the same time every month. Okay, so this should be A93. Yeah.  
Yeah, so I have to check if.  
I think it's Samira is still doing the direct debits, but Impex is more ad hoc. She'll send you saying the customer wants to, you know, process it. You obviously don't process it because you don't have access to payment platforms at this point. It would just sit categorized in the inbox for Cynthia. When you're going through the inbox until you're not doing it anymore, you see those ones.  
We have categories, credit card direct of it. OK, so you just categorize them for this, so I know that can be for that. OK, yeah, so it's just so that way when Cynthia's going in and she's doing credit cards, it's not split into five direct sections. She's got 10 credit cards to do today, she logs in at 12, she processes all of them at 12:00.  
And then it just waits until the next day. So we also, just because, like I said, we want to minimize the amount of times for wear disturbed during a day. I've told all the collection officers that they need to get in their direct debit or credit card ad hoc requests in by 12 o'clock. If they don't, it's not getting processed until the next day. Okay.  
Doesn't matter who they are, even Arash, Marie, Chris. I mean, let's say the ad hoc request, that's like, can you please go and receive the credit card and direct debit payment? Ad hoc is when it's like out of cycle. That's what ad hoc is. Okay. So the normal back process is these days. Ad hoc is, for example,  
you've got, and there's always the same 5 customers in A71 whose direct debit failed. So then Laura will go and reach out to the customer saying, hi, your direct debit failed. Can I please reprocess the card or your direct bank account? And then they will come back saying, yep, you can process it tomorrow. Laura will then send an e-mail going,  
Hi, can you please process this customer? And it's an out of, because it's an out of cycle. Okay. So your normal matches will run on these dates. You'll see that 90% of it is on the 14th. That's when most of your ledges are due. But again, you don't have to worry about everything else because we split it in regions. So you're not having to do everything. Okay. So just going back to the autopsy.  
If it is, whenever processes that, like just one more time, whatever date the collection officer puts in the e-mail, but they must send it to you before 12:00. OK, but not you, because you don't process it. OK, so until credit cards is in dynamics, you wouldn't process it if you get a direct debit one.  
for your ledger that is in D365, then you would do that through D365. And that one would just be, you know, we had moved to New Zealand the week before that court you did on the 6th, I think it was, or the 5th, where it was an ad hoc New Zealand direct debit. So then Laura would have sent the request through, you would have sent an e-mail.  
Logged in at 12:00, gone to go process any direct debits, ad hoc ones at 12:00 in the system, and then I think you're in the DD approval chat. Yep, yep, so then you would just pop into the DD approval chat group and be like, "Hi, ad hoc Nzd for, you know, XYZ customer, can you please approve?" OK, you would see that Lynne was...  
posting. Just copy and paste your messages that you saw in the DD approval chat. It's basically which entity you're doing, which bank account it belongs to, and the date of settlement. That's the main key information that they need. They can log into D3S, which I will show you to see the journal, to see the breakdown of the journal.  
I just say this on my day. OK. OK.  
I'm all done. Any other questions before we move on? No, I'm presuming it's going to make more sense as to what I'm talking. Yeah, it's, I'm telling you now, it's 99% less confusing than it was before. So, it's gone from, yeah, a full day to two day process to, you know,  
This is done in like 20 minutes. Yeah. Okay. So this can be a little bible for now. I might just condense it down so it's not as confusing for the separate batches. So the 214th for A is a new one. I'll pop into one batch. It's just that you need to know that it's two separate products that we're direct debiting. So.  
All of these products now fall under A71, but they are technically separate companies. That's why they are separated. Okay. Okay, so what we'll do is we'll go into D365.  
And it's actually really super simple. We're going to do a payment proposal.  
A customer payment journal.  
When?  
Yep, so see the format that's ready in the system.  
Interesting. Six of 11. Okay, that's one that's still missing. Just want to make sure they have it on your ones. Okay. So basically you can see the format that both Cynthia and Lynne have done is you're going to put the group count as the first part of the...  
description, then you're going to put the entity, so yours would be WBCAU and WBCNZ. The type of direct debit it is, so it's monthly or if it's ad hoc, then the date of settlement, so the date that the transaction is actually supposed to hit the bank. So you're not going to put today's date, you'll put the date of settlement. So we'll go and create one new one.  
New. Yep. I'm going to do AU.  
And not anything, the name? The name will always be there for any direct debit journals, and it's the only time you'll use this type of journal, is this specific journal is made to be sent to the bank. OK, so we'll just BDCBGL. And then in description, basically you can copy and paste the one underneath. Penny test.  
Not one, sorry, the W.P.C. one.  
And then you just need to take TXLAXAKL out.  
and change that to monthly.  
and then change the date to the 14th.  
Okay, I guess we'll do Nzd first and then you'll do the exact same thing, but then we'll do AU after that.  
Okay, so now just like you normally do, we're going to go hit lines or the general number.  
And this is where it's going to be completely different. So the first thing you do is going to do a payment proposal. And the point of payment proposal is that you manually populate the information like we do from normal customer payment journals. This is going to pull any customers that have specific requirements set up in their customer master as well as the e-banking details.  
Into this file. OK, so first step is the header, click Payment Proposal, click Create Payment Proposal.  
Then you want to hit, it's on due date, so we want to keep it as due date. And then obviously the due date is going to be the 14th, so changing in the due date.  
leave the from date empty because you could have a customer that and paid in six months. So we never fill the from date out. Amazing, I want you to expand records to include because we're going to actually include a few things. The good thing is that once you do this and set up your filters, the filters will be there and you just need to adjust the options.  
OK, so hit the blue filter button.  
Okay, so first one, we don't really need it. It's customer, customer, customer account. The second one says method of payment, which we want to keep. So we'll get rid of the first one. I think you can leave it there. Let me check my other one. I don't think it has an impact if you're not filling it out.  
But I want you to add customer.  
I should change the first line in the field section and change that to method of payment.  
What you can do is so that way every time you click a field, you can tick that button at the bottom which says replace the criteria value on look up. When you click into it, it will automatically click the filter. You can select the correct one. Okay. And in the method of payment is where you're filtering the type of customer. So we have customers and if you click the drop down, you'll see.  
We'll select New Zone because that's the first match we're doing.  
Yeah, J, D, Nzd, same thing in second field.  
Amazing currency. I always do currency except for Singapore. Because Singapore, we have customers who have invoices in USD that direct debit in our Singapore account. We don't have this in this ledger, but if you did, then you would not go to that currency. Okay. So for this one, it will be.  
For your A.U. and your Nzd. results by currency. Sorry, I was pulling up all the quarters.  
Ohh, that's why I mean the test environment. Let me get into the real environment.  
Ai.  
So I know the next two fields that you need to put is again, same thing, customer, so add a new field.  
And then in the field, I want you to put exclude from credit management.  
So it's a second option, yep. And then the same thing underneath, do run more, and it's going to be exactly the same, so it says customer transactions, customer transactions, and it's going to be excluded from credit management. And the purpose of these two is  
If customers, if the collection officers have customers that are distributing invoices, we don't want to direct debit them. We want to exclude them, so we can exclude them at an invoice level, which is the customer transactions, or we can exclude them at a customer level, which excludes the whole account from direct debit.  
Sorry, what was that?  
So the reason we're adding those two lines in is because if a customer is disputing the transactions, we want to exclude them from being direct debited. So we have basically a policy of the customers that they must raise a dispute within the first of the days. If they do, they won't get direct debited. But it can be at an invoice level or an account level.  
Some of our customers, which you'll see as you're going through, if you have taken a look, can be billed for multiple products. We direct debit them for all products on account. OK. OK. So, when it says, because while that's the accountant, it says for transaction, let's just get those.  
Ken.  
Make sure you got all the fields.  
And then you need to change the options for excluded from credit management for both of them to no.  
Ken.  
You can delete the second line.  
Yeah, we're not pulling that anymore.  
And then I want you to add back in that line customer customer customer account.  
And then I want you to add in customer, customer, and then customer group.  
Aest my group.  
Can we pay group?  
No, we should, yeah, like that, ohh.  
Amazing. Okay, so the reason we have customer group in there is, I don't know if you've noticed at all, on customers' accounts as you've been going through, customers are actually grouped into different pools, and those pools align to the products that they're in, because obviously we used to have all of those ledges and we pulled them all into 101A. Okay, yeah. So to help define the customers within Dynamics, they were assigned a customer group.  
So we only want to direct debit customers for 101 A. So because we could share customers across the board who may have different currencies or build, and so we don't want to pull them across into this ledger. So customer group is to help you define to only pull customers, call customers. 101A is call customers.  
So, I'm going to get you to filter for this one to customer group 1001.  
And, as you can see, it's core customers.  
Amazing. I like the customer account is blank. Sorry, customer account is blank, yeah.  
So you can print screen this if you want to save this.  
It should save, but just in case sometimes they do a refresh and your options is OK. Ohh, OK.  
To like tonight.  
Okay.  
OK, yep, and now that that's ready, we're gonna just scroll down to open advanced parameters. I'm sure there's nothing in there that we fill out.  
A lot to check customer balances.  
And what this does is, instead of separating customer transactions, when it populates, it's going to combine them. So that way, the customer is going to get direct debit once, because what happens in day 365 is if there's multiple lines, then the customer is going to get direct debit and multiple times that we don't want to dwell. OK, and then click on in background.  
No, I'm going to touch any of that. OK, you can click OK. Now it's going to bring up all the invoices that are currently due by the 14th for customers who are on direct debit. So that all those fillers, I want you to do that on time. No, you will need to change the ones that say the payment method.  
and the currency, but you shouldn't have to change all of them all the time. You will have to change customer group because you're going to run a second set of direct debits for AU. So you run one for AU core customers and one for Smart Gray customers. Okay. So before you do anything and you get out of the screen so you don't have to jump back in,  
Is you want to click all? Yep, right, just click it normally, then click multi-change, multiple change.  
Okay, so click due date.  
Actually, not due date, not due date. Pick payment day.  
And the payment date is going to be the 14th.  
And the method of payment will be the WPCNZ.  
I think it's DDWBC, that's why.  
Yeah.  
Then, payment specs.  
Ticket, and then just choose that it says only one option.  
And then, bank account.  
And that would be bank account forty-six.  
Amazing, and then we don't fill out the payment field. Then click OK. And this will go in and fix any, because sometimes the collection officers might delete some of that information and you don't want to manually populate that, especially for the bigger files that have 300 customers.  
This does it all for you straight away. Okay, so once that's done, you can click Create Your Payment.  
Thanks, Cortana.  
Should wait to see the bigger file. Okay, so now that's all done, you need to perform a few checks. The first thing we're going to do is I want you to go to your credit column and make sure that there is no negative amounts.  
So, just scroll down. Oh, the sum says there's nothing, but sometimes the credit column will actually just be a minus. So, take a look, squat these zero balances or minuses, and we'll need to remove them. I'll look at that one bank account.  
On my son.  
Can you select?  
Ciara.  
Home for small.  
Okay, so yeah, you're just going to check for any 0 balances, any negative amounts. They will stop you from posting the journal. It's going to come up to you anyway, but those particular ones are sort of new, but it's just easier than clicking validate to probably remove it, invalidate again, just checking all those things before you can click the validate direct debit posting.  
So, once you've gone through and moved any negative amounts, removed any 0 balances, check that the bank account is up. You also just check that the method of payment is also not missing. Yeah, and then you also want to do one more check.  
And that's to make sure that no customers' payments are supported.  
So, like, just checking my name is not, yeah, so just making sure that there's no duplicate customer lines. If there is, we need to combine them.  
Well, that is very similar, but the last regions are different.  
There's some of it.  
Okay, so see that, we're gonna have to combine that.  
And the reason it splits is the system has an issue with combining.  
Transactions with different transaction types.  
Can you screenshot that for me? Actually, can you export it out for me?  
Just all of them, just just right-click X for all, right?  
Thank you, and then just drop it in the chat, send it that is still appearing.  
Shiny.  
OK, so then we're going to go through and basically combine them, so...  
add the amounts together. If you select those two lines, it will tell you the total.  
And just to get.  
So it's 230470, so then you're going to change the top line to 230470.  
And then delay the second line.  
Yeah, OK.  
And, basically, that's what you're gonna be going and tracking, so just check if there's any more.  
OK, now you can click holiday.  
and you're going to do validate direct debit. So I know where this is clicking simulate person, but simulate person is going to try to post that as a journal. We don't want to post it as a journal. We want to try to post that as a direct debit. It will give you 2 completely different error messages.  
OK, so I found an issue with...  
The journals, what you want to do is when it says exception found in journal batch number, this is good because it teaches you how to troubleshoot. You want to go to the exception list.  
In the top header.  
Yeah, and this is going to tell you the error. Okay, so what went on here is we've marked items for transact for settlement, but we haven't got anything at that third item that they were trying to settle. So we were two options. We can delete that item that it's marking for settlement.  
and just have it pull that amount for account, we can go in and add that certain item. Okay, so what you can do now is go back, we'll go to that customer.  
And I would just clear out the marked items.  
Clear up more, so at the top you can see the button says, "Do you mark transactions?" Yep.  
Okay, so it's telling me that these ones are marked for settlement, and that's why it's flagging that this amount doesn't match the amount that you've populated and killed. Okay, so we'll go back.  
And then I'm gonna hit settle transactions.  
and see where it says mark and then those two are ticked. You can just tick the third one, it might separate it again. You can just untick it and leave the value of that count for it to pull.  
Because we changed it. Oh, okay. So...  
So, it's separating it because they're two different general types.  
Because it's one, one, so these journals are generated differently; one's generated in Dynamics, one's generated in Cargowise. Yeah, so should I leave it as all one or I would untick it 'cause when you come through and settle it, you can just go in and so when you're not clicking one and then just unclick.  
Both of them, because it's flagging you that there's a difference between the amount that you've popped in the journal, yeah, and the amount that you've ticked, so untick all of them, yeah, and then it will allow you to still settle the full amount, so that's okay, yeah.  
Click no.  
You want it to change, you want to keep it at the 2300, just make sure nothing's changed.  
Not changed, maybe even more ticking. It's not changed them now.  
So I'm just typing in again the amount.  
Do you remember that amount?  
Think it was up.  
Okay, now you can clear that the exception error. Just click X.  
Then, validate the directive again, and you should have no errors now.  
I'm not gonna lie, I'm a bit confused when, but Michelle, you get to do this three times now, and then in another 10 days you're gonna do it again.  
So, you have two batches; it's the only load that has two batches, and on top of that, you get lots of ad hoc, so you have plenty of practice.  
And New Zealand's actually the smaller account, which you probably realize while you're receiving it. Australia's like 300 customers, I think it's like 271.  
OK, OK, so then what we're gonna do is the next step of this is pop out of the journal.  
Outlook. Yep.  
And then just making sure you always highlight it in your journal is you want to go to the top to the button that says workflow.  
and then click submit and this is going to submit the journal to the approvers. So the approvers are myself, Arash and Chris. So once they'll get an e-mail saying hello, actually I think a good example.  
Let me show you what that looks like.  
Could it go spend it?  
Basement of service.  
Please approve direct debit journal, and then it gives you the journal number, the batch number, and then obviously the description of the journal. That's why the description is so important, because that's what gets sent to the register. So, you don't need to put a comment, because they're going to see everything you've put in your description and the journal number, so they can go in and click you.  
In breakdown, so you just click submit.  
The only time I'll add comments is if there's an issue and I've had to submit something multiple times. If there's an error from running a test that I need them to approve, they can see the comments. So like if they say why have you submitted Hong Kong 6 times, I would have commented this. They don't have to ask me, it will populate in the journal.  
And then to our left. So then we do nothing until they approve it. So it could take them now to approve, it could take them five hours, they might not even do it the next day, until the next day. That's the whole point of the Dd approval group. It's your responsibility as the receiving officer to make sure that your directors get approved that day. Okay. And Ray is really big on making sure it gets approved that same day because we've had issues where  
direct debits haven't been approved for three days. And so then they've missed the batch. Customers have had funds removed from other debtors, and then they don't have enough funds to pay us. So we need to make sure that it's always running off time, which is also why I like to do the direct debits. Oh, because if there is an issue, it allows us time to trouble shoot. So if I'm not in,  
you can always reach out to Cynthia or the direct debit team and they should be able to jump in and assist you with that. Okay.  
So now that, sorry, because these are checking on the 14th, but it's the 12th today. What was it going to be doing like 2 days before, is what we said? Well, the 14th is a Saturday, so it's not going to get processed on Saturday. We always process it then the next business day. So we're actually going to, so I know it says the 14th, but that's the normal day that the batch is on. Actually, no, the same thing.  
When we do the create and send, it's going to be the 15th, not the 15th, the 16th, the Monday. We're not allowed to direct debit customers, are we up because their direct debit agreement says we'll direct debit them on the 14th or afterwards for their invoices. OK, but we'll do that next part once.  
they go in and approve. So what I want to show you before we move on to running the next one is how you can track what's happening, who's approved what, so that way you're chasing the right person. Because sometimes Chris will be like, I've approved it, and Rush will be like, I've approved it too, but you only can see one approval. And then it's going actually known.  
Chris, you haven't, or actually haven't approved it. Can you push it up and then approve it? So, go back to workflow.  
And then view history.  
It's going to give you a breakdown of where this workflow was sitting. So you can see you submitted the journal for approval. It's now being assigned to the approvers. And then if you keep scrolling down, we'll tell you if anyone's jumped into it.  
Another one. Yeah, so no one's jumped in to approve it yet. But they also won't jump in until you send that message in the group chat. So now you're going to open up the DD approval chat. Are you going to? I'm going to do it after every single DD or will I do it at the end or do it as you do each one.  
Australia is going to take a lot longer, so we might as well get New Zealand done and out of the way.  
Okay, so just...  
Especially because you got a deadline after 15 minutes for Chris.  
I might drop a screenshot, and send it.  
Just to have a copy.  
What it looks like.  
We.  
Amazing. And then while you've sent that message, I jump in and start doing your second one.  
So, next one is plus new, same exact thing, Dd CPJL.  
Copy the one underneath and then just put change it to a U.  
Yeah.  
Amazing. Shall we do the download now?  
Uhh...  
One, two, one, two, and...  
No, it's the exact same way that you would go in to a normal customer payment, hotlines or the hyperlink of the journal.  
And then it was.  
Payment.  
Brilliant. Don't worry, if you start going the wrong direction, I'm going to try. So, have you noticed that most of the fields are still automatically populated? So, it's going to keep your last settings, so then you're only going to have to really change two fields, which is...  
The method of payment and the currency.  
Ninety percent of the time, we unfortunately have one more batch or smart, so we're going to have to change and select that customer group. So, you want to change customer group right now, but that customer group is still core. They're the main ones, they're the biggest ones, and then once we finish this one, we'll go and run the smart one, so that's all correct, nothing else has changed.  
Okay, and then see it with the selected, so you usually don't have to click anything else. You still have to do the changes of the multi-change for the dates in the bank account. And as you see, even when you do it, things still don't populate. Used to be like 70% didn't populate. So. All right. So when I go in the next time, I'll just be changing the due date.  
And then those two bank things, and that's it, apart from the, apart from the screen, where we have to do all of it.  
So you still, unfortunately, every single time, we need to do the multi-change and putting in the payment date, the payment specs, the method of payment into the, I don't know if you remember this part, but you're going to select all.  
Multi-change.  
Yep, so what you do is then change the payment specs automatically going to change because the payment specification is different. Yep, then you've got to make sure you change the bank account as well to 45.  
So, when you run the end of month, it's gonna say the 14th, so you just have to remember to change the date. Yeah, OK.  
Yeah.  
Let's remember.  
Okay, and then I'm checking.  
That there's no minuses, there's a minus.  
Yep, so go back to this for the exact same customer.  
No, it's different colours. Oh no, that one and the one underneath.  
That's odd, I should have combined it.  
Oh, wait, no, you're still in multi-change. You need to click Create Payment.  
Cto.  
So, I've already clicked, yes, so we've got to click the next part, which is going to pop later into the channel. I don't want you to check all of them. Nope. Ticking would be to remove or delete any lines that you don't want. But generally, because we're trying to do 0 manipulation and it should be maintained by the collection of something, unless you get a message like last minute.  
Laura's like, hey, this customer doesn't want to be in direct debit, so if you haven't run it, can you please remove them out before she gets around to actually removing all of their data? You'd go in and just quickly delete that one line. But as you can see, you've got filters at the top, filter by customer name, even control F, whichever way you want, and you delete out that line so that customer doesn't even get direct debited.  
To whom the baby comes?  
Okay.  
And then I presume the third was going to be back on 29.  
No.  
We only have the two bank accounts to direct it from. OK.  
So, now I'm checking what it says.  
So those one that you saw before, they should all be clear.  
And.  
But these OK to be done it or not.  
None. So just check if the customer, if the customers, I would at the top where it says account.  
Yep, yep, change it to AZ so it's sorting because it doesn't even look like it's in any sort of order. And then, yeah, so you're going to have to go back and find those debits and see if there's anything you can match them against. If not, they get deleted out.  
Okay, so yeah, so then you just tick that line. You don't have to tick one by one, just keep scrolling and finding them. And then as you're going, just...  
So then you have to delete it.  
Yeah.  
The.  
Sorry, I can check this in again.  
So if you don't tick it in that sidebar and you tick it in the middle, it's going to untick everything else. So you've got to make sure you tick it in the sidebar so that other one is unticked now. The one that starts with A.  
But then, today.  
Mhm.  
And then...  
Check my board.  
So, what you can do, why is it not 'cause I'm really lazy, is just...  
Was it? There's just something in the customer settings which isn't allowing you to populate.  
And then.  
Also, if you do 2 asterisks with a space in the middle, it's actually like contains nothing, so that way you should feel touch anything that's missing. OK.  
So, if there's nothing missing, then it might wanna be, yeah, um.  
Okay, and then it's just the probably pop up back in alphabetical order, and then check if there's any duplicate customers.  
She's probably on accounting to do it yet.  
So I know this feels manual, but again, nowhere near as manual as it was before.  
I didn't say it right.  
200 and twenty-six customers, she's using it 270.  
I wouldn't worry about it. Maybe between now and last month, 50 customers have opted out.  
There's more.  
So, take them both.  
Yeah, to see the total. I'm just combine one. Yep.  
Enter the one that has the invoice number, yeah, but I just gonna have to remove and clear it out anyway. It's not doing anything. If you see that filled up, you might.  
Is it because it's textual on Skype?  
Just click once, it's just a bit funny.  
Oh, I was not five or six.  
Why is it doing that to me?  
Told you I've never seen so many shift control. I know I've seen my whole life and I did the testing.  
Thursday in July. Yep.  
OK, then delete the second line.  
And then once that's deleted, then, oh, I love how it jumps to the top. Scroll back down to that customer.  
And value.  
I think this was magic. You've gone past it.  
Yeah, Magic Hugo.  
So, very fast, so I gotta go back to it, yeah, 'cause remember we've gotta untick 'cause it's gonna give you that error, but the several transactions being so view more transactions, so several transactions.  
Few markers, just to show you what was marked against it. You just want to uncheck, uncheck that. OK, nope.  
Amazing estate this time, so still 5000.  
Cool, cool. OK, so then yep, it's just working through.  
What?  
Okay.  
It's all good.  
Okay, so now that's all done, same thing. I'm going to go validate the direct debit.  
Just one day, a bit longer than the other.  
Five times the amount of customers.  
That's right. We're going to practice this again in about 10 days. Do you have another batch that you will run on the 26th or the 1st? And if anyone tells you to direct debit the AUN New Zealand customers, unless it's an ad hoc, before the 1st, you say no.  
Okay. These customers cannot be direct debit portal first. You will have some people who will ask your direct debit customers earlier than their actual agreement. Yeah. Just tell them no. Or if you're not sure, just check with me. Okay.  
I see everyone. Thank you. I think I will log into this workplace.  
Also.  
I know I don't get holders here, so do I have to ask?  
For approval for that, OK, do you need more? I think we went through the spreadsheet, yeah, yeah, so just check if anyone's on late, and then if no one's on late, check with me first, yeah, because I usually am the one that Arash will check with, if it's OK, and then just say I spoke to Maree, she says it's all OK, and then you obviously check to make sure you've actually spoken to me, and then...  
Yeah, when were you planning on taking the link? Next year, like, more trash time? No, I'm not gonna watch, but it's fine 'cause I can work in the receiving team. OK, yeah, I just support you guys 'cause I used to work in the receiving team. OK.  
Amazing. Oh, look at that. Zero errors. So now you can do the same steps. We're going to go submit this journal.  
Okay, goodbye.  
Yep.  
And then workflow.  
To knit, and then it's the same thing.  
Okay, and now we're going to do one for AU. It's a separate batch because it's also a different date. So it's for customers that have due dates on the 15th and it's for a different customer group. So this one, you can copy the one underneath.  
And then in monthly, you're going to change it to Smart Fight.  
No reason to leave. I'll keep it up. Yeah, no, unfortunately, the character will miss it.  
Fifteen, yeah, yep.  
This one's a little bit easier because you're going to keep most of those the same. The only thing we're now showing you is the customer group for this one. Okay.  
Oh, it uh, let me think.  
Play.  
Gym 10th is going to be changed to the 15th.  
Yes.  
PGs kept.  
This is changing. Nope, no. Change to the customer group. So the good thing is, is if you click the drop down, you don't have to remember the number. It's going to say the customer type. We're doing smart for our customers.  
And then, okay, this one should be a very short list for you. I think there's like only four or five persons left, yeah.  
Six, 7, 7 customers. OK, and so exact same steps that we did before.  
Multiple.  
15th. Yep.  
kept the same, kept the same. Yep, kept the same. Yeah, everything's the same. We now only run direct debits out of bank account 45. They use their own bank accounts, but once it's been merged them from the 1st of April, they're all now direct debited out of the one. Then create payments. Yep.  
I like this one the best. OK, looks like everything worked for this one, and then no negatives, the bugs.  
And.  
Cool, and...  
Then, validate direct debits.  
Yeah.  
And then back.  
And that's it. Nope.  
Was so, yes.  
That's right. You get to do this every month, twice a month, and you'll be doing ad hoc, which is the exact same process, except they'll be like, can you direct out of this invoice? So instead of doing a payment proposal, you're just going to pop the customer code and the invoice.  
Awesome.  
Okay.  
Okay.  
Amazing. OK, and so I don't think they've done anything with it yet, because obviously no one's commented it in the chat, but sometimes they do it and they forget to comment, so that's where the workflow history comes into play.  
Yep, so as you can see, no one has done anything. So we can't do our next part, which I guess we'll come back into the room to do the next part until they've done theirs. And realistically for A, U and ANZ, we can do it on the day, on the 14th,  
But again, the only reason I don't is because we end up having so many issues. So I'd rather do a day before, at least two days before, just to make sure if there's any issues, we can fix those in time for the director to run.  
Crazy, somebody's told me about this.  
Oh, okay.  
Cool. I will jump in into the second batch of approvals because Chris is in a meeting.  
Because you need to. Yes.  
Make sure no one's doing anything, don't you?  
Crazy.  
Get fixing my thing.  
Ohh, no.  
Did you come in on your bike as well? No, I haven't ridden my bike yet. How come? I was going to start practicing on Saturday, but it started raining, and then Sunday it was raining as well. Can you not ride the bike in the rain? Just because I've never ridden a bike before, so I have. But you've never ridden an e-bike? No. Oh, interesting.  
I know I have a death wish.  
Yeah.  
So, wait, but you've got your license provided or not? I went and did you have to do like a learners course? Yeah, so I've got my learners. OK, yeah.  
Interesting. I don't know how long will it take until you do your test. So I can go for my Ps in three months time, but I'm not going to go for it until I've had plenty of practice. So it's going to teach you like an actual...  
Teacher, like somebody you know.  
It's so weird, it's not letting me approve.  
The second one.  
Hmm, true history.  
Sorry, what?  
The AG one is not letting me approve.  
I don't know if some rushes and then let me just check.  
Yes, it's because he's in a he's just doing sports checks.  
Cool. Once he jumps out, I'll approve that second one and we can actually do the second one. Actually, I think we can actually jump in straight away and do smart break because I'm 90% sure he's approved that one and I've approved that one. So we can just click refresh.  
Yep, now what I want you to do is that one that you already highlighted on, click workflow.  
Quick history.  
Okay, and we're going to go thick. So, both me and Arash have gone in and approved, so this is where you check who's gone in and approved it, and then it's now posted that batch journal. So, the next step that we need to do is actually go into the create and send and send these off.  
Just gonna.  
Yes, he's out of that second one. I'm gonna approve it.  
Okay, it's not letting me approve it. Let me try from here.  
Play.  
Yes, OK, so once they've approved it, it does take a couple minutes to appear in the create and send.  
So, what we'll get is, I'll get you to pop into the create and set module, take a look to see if anything's populated yet.  
For instant, you should have favored it on your first day.  
Mum.  
And we've never used this screen before, so it's very new.  
Amazing. So that first one's come through. You probably have to start refreshing after we do each one.  
It's all right, it's going to take a couple of minutes. So that first one's into, we see you don't just go and click on it, it might not be yours, etc. So what we're going to do is we're actually going to view the payment. So again, ticking means nothing in here, making sure it's blue highlighted.  
because that's the one it's going to go into. So I want you to click select, view payments at the top. And this is to confirm which director that it is. So it says DDWBCAU. This is obviously the smart one because it says payment detail with seven lines. So then obviously, we just make sure all the details are correct.  
Just in case, click View Payment Details.  
There you go. And so that's your breakdown of customers. So what I like to do is note down how many are in the actual journal that I populated, and then I go into here and just make sure it matches. So again, I would insert your footer so you can see the value. Don't hit the value in that previous screen because that's in USD. You need to jump in here.  
Click the three dots.  
Insert for our show for our.  
and then click the plus down the bottom there. So the footer is web, so when you see total rows, that's the section where the footer is. So, yep, and then just click some.  
And so if that matches what you originally saw and the amount of customers, then you're like, yep, okay, this is correct. So the good thing is that it already tells you the rows and the rows is the amount of customers and then the sum, which one are we in there moving forward. So you can just make sure that nothing's missing. So we just do a quick check.  
Bank account is correct, amounts correct, currency is correct, method of payments correct, and payment dates correct. You can also, if something happens, come in here and change the payment date. So you can see how it says date is 15th, and say you were supposed to put it on the 16th, which we...  
because the 15th of the Sunday. You can do a multi change, but to be honest, it's not going to do anything in the screen. What we need to do is we actually need to go back to the create and send.  
Or having a bit of an issue that SKD is currently working on is it's supposed to take the date that we put in the file in customer payment journal. It doesn't. If you don't change the date, it's going to submit the payment today. Obviously, we don't want to do that because that's direct everything to customers early. So go back one more.  
So can you say the effective date? The effective date is the date and I process it. We need to make sure before we click begin processing is that we change it to the actual date we want to direct debited on. So effective date, you're going to change to the 16th. Okay. So it's always going to be the next business day.  
If the business day falls on a weekend, yeah, amazing. OK, so then...  
Um...  
Have a lot.  
Okay, tick the select button.  
And then you can see that the next action has appeared and says create and send. So this is the part that's going to send it to the bank. So you want to click begin processing all the way at the top.  
So that's going to change the date within it. So you have to for now, until we get a fix, is change the date before you send the file. Otherwise, customers will get direct debit today. Okay. Okay. So anytime you're safe is if you do UK, because UK Bank won't process any files till two days later. Okay. So unfortunately, you're in AG, so you need to check that.  
every single time, but I generally send a message to you separately, just being like, FYI, when you're submitting, don't forget to change the effective date.  
So I can say, and this is where I was saying, something incorrect is the effective date underneath for two transmitted files is incorrect.  
and they're big batches. So I don't know if you can see the amount for one batch is 4.7 million, almost 4.8 million. It's gonna get direct edited out of customers' accounts today.  
So it's a bit of a big view. Look at your other two accounts, your other two payments, are now ready to get processed. But we put the four week within that one as well, so it doesn't matter. Because of all, why does it matter? Because the payment journal date doesn't have any impact on the date that we populate it to the bank. It's going to, the bank's going to press some date and populate in this.  
Wow, so even though the last one, the one that was just changed to the 16th and the 15th with them, that's fine, leave it like that. Yeah. Okay, there's nothing but just this. Bankcards might be like, hello, but as long as it's not future dated, it shouldn't impact them. So sometimes, like say for example, you've hit the 30th in the file, you've clicked the first, you've forgotten to change the effective date to the first.  
And so, it's been processed on the 30th. You'll have to reverse that because it's in different periods, but if it's not within a different period, they can just go and click and match, and then their sections, so, so that, yeah.  
Okay, view payment detail and you will notice your footer is there. There you go, 3.941 mil, 225 rows. So then I'm still checking. I will check for duplicates, it's just checking that the method of payment is correct. It shouldn't really  
do any of the like negatives or the double lines for customers. The only thing you're checking is method of payment is populating, offset account is populating, and the sum as well as the total amount of customers match.  
Who do have issues sometimes where it processes and how the customers have for some reason?  
It just decides, we only do 40 customers instead of 200, so you gotta pick stuff like that up straight away, but sometimes you can just like not process one, so that's why you just need to always check your file. That's why I prefer to do it one by one, because I do the first one at you. OK, this one is 7 customers, go submit it, it's 7 customers, it's the same amount with no issues, then roughly again.  
Yeah.  
How long this is now, it's US to remember. So if the screen is US to ignore the screen.  
16, 7.  
They can post this.  
And these are sent off from batches, so the batches run every hour. So if someone goes, hello, I need this process ASAP. Can you please do it straight out? No, no, we can't. It's at a batch. So we can click it now, but it won't get sent to the bank until the batch is sent through to bank fabric.  
Just to confirm, when you change it in the effect of it in this column here, that is the actual date it's going to be taken out of the process. Yeah, we definitely look at it once we process the outbound file. The actual date that you'll get processed is the date that's at the top of the file.  
Why is it changing my date again?  
Sorry, I just...  
OK, then in this, select.  
Yeah.  
We found you.  
Get it online.  
Crazy.  
Okay, seems fine, so then I go back again.  
Yeah.  
OK, again.  
Then begin processing.  
Yeah.  
Mine is not on the table on my eyes.  
Mm.  
Well, that's basically directive.  
That's it. Yeah. So it feels like a lot, but once you've got it, yes, like it is. I'm only ever going to do 3. Unless someone's off and you have to do their one, you're only ever going to do the ones that you're looking after. So the whole purpose that I've separated regions is that you're fully responsible for whatever happens in that region.  
and you might ever get blamed for someone else's work. So even if someone's awake for a week, right, you're just stepping in and feeling for that person's role. You're not expecting to do anything extra for that person's role, you're just truly receding. I'm not expecting you to do any additional tasks unless they're month-end tasks where you're going to have to jump in and do those types of things. But outside of that...  
if, for example, you're away and Cynthia has to jump in, all she's doing is doing receiving for the day, nothing else. So, it's also to ensure that, like, you know, if you set up your spreadsheets in a particular way, you set up the workflow in a particular way, someone jumping in is going to mess up. Okay?  
And then that's it once, that's it. Yeah. And then you've got another batch that will process on the 26th. So you can put yourself like reminders in your calendar if you want. To be honest, I will only remind you for the next month, and then I won't be reminding you anymore.  
Sorry.  
the 12th of every month, and then the 26th of every month, you process it, and then you can put it in your little calendar reminder that you process it for the 14th or the next business day, and then your one that you run on the 26th, you process on the 1st or the next business day, and never earlier.  
Does my what human says?  
Okay.  
We will have to do another session later, but that will be to do the direct debit reversals and what that process involves. But we can't do that until that stuff comes in, so you know what to look out for. Love you to do. The direct debits we won't be doing until next week, so probably the 17th, because we will look at  
Just because the way that the screen works, the process customer set on the screen, I don't know if you've noticed, but you don't see everything on the bank account. You only see payment types that the D365 team has set up to flow through to our screen. So sometimes direct debit, reversals, any refunds don't flow through to our screen. So you need to check  
It's called import bank statements; we would have favorited that on your first day during dynamics. You go into that and you can see the transactions, and then you'll be able to see, yes, so we're going to run through that one next week, just to make sure you know how to do that and pick that up, because it's really important that we do do it.  
only because when we're doing reversals, the team, we don't process the reversal. It's automated now on 90%, but we still need to check to make sure that it's automated. Is that, say for example, we have a customer who's supposed to get direct debit at 100K. You don't pick up or you haven't checked.  
that that reversal came through. Laura doesn't go and chase that customer because it's showing he's paid on the account. Then it's the 29th bank records like, oh hey, we have to book this reversal in. People, Maree goes, how come we didn't chase this further? Why didn't we check the bank account? Why did we not post this on account? Why are we even finding out about this now?  
So we just need to check the input bank statement, but I'll leave that for when we go through the direct debits, because the main thing you're going to be checking is when direct debits are processed. And you're going to know because you process them. No one else will be processing your direct debits for villages. That includes adequate ones. The only ones that are going to be processed is going to be credit cards, because you don't have access.  
And are we gonna run them through one that's ad hoc together? If you get an ad hoc one, we can run through an ad. Will I get it to my personal inbox? Nope. That'll be if you're not getting any communication to your personal inbox. OK. You, if anyone messages you at your personal inbox, you then tell them to e-mail AI Inzo, because the thing is, is...  
As you have seen, we have a rotation of receiving offices constantly. If someone's away and getting stuff personally, if you're off or if you leave, we miss all of that communication. So especially when we share things like bank statements from particular ledgers, redirect them to send them to ANZ, that associated inbox that we all have access to. Same thing with the bankruptcy that simply added you.  
Yesterday, if anyone in those chats reaches out to you separately, please ask them to stay in the ANZ chat, because Cynthia is a program and person receiving person, and then flag with me any issues in those chats. I used to be in those chats, but I jumped out only because...  
To be honest, on the day when they're doing bank rec, you can get hundreds of messages. So I will maybe jump in if you start getting a bit of a hard time just to, you know, push back on them and ask them to give you space. But to be honest, as long as you're on top of your workload and you're doing all of your ledges every single day, and then when the bank rec comes through on Mondays and Thursdays and you're actioning those items, there shouldn't be an issue.  
So month end is only a crazy if you're behind in your workload. But if you're doing it every day, you're not going to be. And if bankrupt's doing the right thing and flagging issues early, then, you know, same thing. There might be any issues. I did have another question, sorry. I think we went through this book.  
Not Natasha.  
This one, do you want to keep recording or do you want to? Yeah, yeah, no, OK, please, yeah, and...  
Laura had said that this was posted to the wrong account. Oh, I think I remember this one. You actually said that this one belonged to a different account.  
So, so I would just go to the customer's account, much easier, go into customer's account and reverse it, because trying to find that payment journal.  
is going to be hotter.  
So.  
Mm.  
Okay, this is all the problem account. So, I'm reversing this one. So, reverse transaction. So, it depends on how this was created. Was this manually populated or was this populated from Treasure Automation Suite? So, you've got to remember those two different types because you can only cancel.  
Payment that are generated by a Treasury Automation Suite, if they're customer payment journals, you need to reverse it.  
I'm gonna assume this is Treasury Automation Suite. Doesn't matter why not you do it if it's not the correct one anyway. So click cancel payment. 90% of them should be... I don't care what you mean by that about that. Treasury Automation Suite is that auto... Well, automatically completed the process customer settlement screen that you go into. Yeah, that's Treasury Automation Suite.  
Yeah, and then what would be manual, so any annual bank statements, so CCES is going to be manual, we don't have a bank account connected to that. WiseTech Academy is going to be manual because we don't have a bank account connected for that. So anything that we're not doing through the Treasury Automation Suite, which is any bank accounts that aren't connected,  
is going to be ones that you can reverse the transaction. Anything from Treasury Automation Suite, you need to cancel for the payment. OK, well, I haven't done CCS yet, and I haven't done my CCS. I wouldn't do CCS until you get something from BankRec, because they only get two payments a month. So I'm not going to ask you to go check that every single day, knowing that there's only two payments a month that comes through.  
When Bank Rep flags it for you, then you can go post it. And again, it's not an account that we're really chasing. It doesn't really have a collection officer. We're purely posting it for posting it. So when I click cancel payment, we'll just click in OK. Always put a reason.  
And this is for order, not reason. Sorry, that hasn't been populated, just a reason comment. So that way, if I look at history, if you want to look at why you did something, you know why. So just, I would put DEI, which is data entry, incorrect data entry, and then you would put dash, and then the reason why.  
Populated on an incorrect customer code.  
Okay.  
Call cancelled.  
Okay, so open up, there should be a reason why, not, I'm not that sorry, the payment can't be cancelled. Oh.  
Ohh, I can't receive the message. Click on your notification bar.  
What is that? See how this go on the right-hand side? Yep.  
Okay, that's interesting.  
Okay, that number can't be cancelled because the account has been reconciled.  
Interesting.  
Okay, just click reverse and then try to reverse instead.  
Bank account number can't be requested.  
True.  
Qube.  
No, the balances are full now. So that's fine. We can still fix this. It's just you're going to have to do a transfer.  
Okay.  
That's okay, you get to 900 transfers. Well, I need to see why you can't with us. Can you do me a favour? Can you go into the CBJL? So it would have been one of your ones on, gosh, I don't know when you posted this, I'm assuming yesterday. Yes, you would have posted this one yesterday. So filter to the ones you posted yesterday. I would try to do this.  
You have to go to customer payment journals.  
And then.  
Show all, because this one is a posted journal.  
And make sure you use it credited only.  
Then, in the post date, change it to the current date.  
10th, or yeah, well, I think the date is the 10th when you posted on 11, so just do the 10th to the 11th.  
oh my god, you guys is like me.  
It would have been one of the first ones I did that day because it's back to 45.  
Can you go back to?  
Customer transactions and your link.  
Yeah, I have this link.  
I'm just going to come up. Oops, that's wrong person.  
I know if it's going to come up with all the fields.  
That I have probably for it, it might not.  
But this will also have the...  
I should have the Gemma number for you.  
Okay, I want you to scroll to the right. Yeah, I think you have to add columns in, then keep any of my columns. Okay, so in the three dots.  
Insert columns.  
I want you to insert customer account, which I can actually see.  
This one, yep, and that's the customer code, and then I want you to, and then I want you to add a general.  
Stop in general, search it.  
You have to click enter.  
No, neither of those are correct. Can you put an asterisk in front of the journal?  
Nope, all those are incorrect. That's fine. Click Cancel.  
I don't remember how to find this because I'm not to find anything in ages. Let's see what options are available. Just scroll to the left.  
Keep going.  
Actually, I just realized in your...  
We're seeing switch it. You download the journal numbers.  
if it's linked, if it hasn't been unlinked.  
Should be to the right, look for a journal, see journal batch number.  
Okay, find that one.  
And that.  
In Payment Journal, so the second tab.  
Yep, and then general brush number.  
There you go. Now click on the lines of the link.  
Okay, and then at the top where it says reverse entire journal.  
Let's try from here, click use existing dates.  
Right, you put the common in D.T.I. Yeah.  
From strange things.  
Good thing about doing in the screen is actually gonna give you a if it's there's an error.  
Okay, so it's giving you a reason. See what the reason is. It has, it can't be cancelled because the account has been reconciled. Payment can't be cancelled for voucher 35180.  
But it wasn't Arkansas. Go back.  
By reconciled, it means that there was an invoice that matched the amount, because I think I'm pretty sure there was for that one. That's why I was confused.  
Because the issue is, you saw the full value on the customer's account. So it's not matched to anything. So you should still be able to cancel it. Click on voucher. I don't know if you remember, we did this in one of our sessions.  
Yep, I'm going to try canceling it from here.  
Serve last transaction. Yep.  
Yeah, OK, so.  
I need to investigate why this isn't cancelling because I saw the full balance on the customer's account and you can double check that if you want. But you will see that in the balance it says the 8302 amount, so it's not matched to anything. So you should be able to reverse it. What we can do if reversals aren't working is you can do, similar to the intercompany that we did as an example on Friday,  
Is we're going to take it out of 1 account, so we're gonna debit it out of the account and put it into the correct account, so whatever account Logo was saying it goes into.  
I think it was one at the same time without one more on the end of the code.  
Different.  
Eft.  
Okay, so we're just basically going to do the transfer of two lines. First line is taking the data of the account and sitting in, so it's a debit for that amount. Second line is a credit to the correct account. So I'm going...  
Customer Payment Journal.  
And then just new, yeah.  
This is basically how we transfer funds between account into company, right back, you know, incorrectly written off.  
Um, bank phase effects.  
Okay, and then for the description, always put what we're doing. So transferring from, and then put the customer code to, and then the customer code we're putting it to.  
And then always take it.  
In your description.  
Yep, amazing. The lines.  
Okay, so first one will be the one that you're taking it out of, so the one with the one, yep. Don't fill out any other fields outside of the debit.  
So we want to take it out, so we are going to debit it out of this account.  
So, the amount, we will remove the amount. So, go with the debit card.  
Nzd.  
Yep, so you do, and remember, we're not touching the bank in any transfers, so the offset account type must be ledger, and you will always use.  
The Benjamin Theory.  
So, on the offset account type now, what account in the very scrolled way at the top, yeah, bank.  
Why did they do this cheering?  
My wrists don't include the K.  
Oh, was that wasn't it? Yeah, it will auto-fill out the rest of the fields. OK, and then next one, base the same thing, so do debit and get out, and then don't forget me to put the description in for both, and the description will be the exact same description and you populate it on the outside of the journal.  
So you can jump out, copy the description, and then jump back in.  
Do not work.  
What is?  
Buzz.  
Every time, mhm.  
And always, just in case I'm not here to check out until you become more comfortable, always validate the journal. To be honest, it's not going to post it if there's something incorrect anyway. The only time it will post it is the bank-to-bank pairing will post incorrectly because it's seen as a singular receipt, the back and forth. So it's not going to know that, you know.  
It's incorrect, and so always double check your journal, but that's not gonna get picked up in a validation anyway. Yeah, so am I seeing that you can click post and you just need to go into those accounts and match it. So I don't know if you remember how we went in and matched.  
One 2 seconds. That's right, practice makes perfect. That's why we do these things.  
So, that's been posted.  
Um, okay, too much. I presume we were not all customers.  
Yep, and then just to those two accounts.  
I would just include it without the code to both of them come up.  
Without the one, sorry.  
Yeah, and then you just go into the first one, yeah, transactions, go in and match.  
So, doing that, so you can just click and match.  
Everyone watching them. Interesting.  
Was this already transferred?  
That'd be one.  
Is this okay? Yeah, because I thought I wouldn't have just matched it to a random account without being exact. So I did match it, but then something's happened. Where is that correct? I don't know what's happened. It's one while I go and investigate what's happened.  
Just done right back to Laura saying that it's been posted on the, what's the date on that transaction? Is it the 11th?  
Yeah, no, okay. Just um...  
That's all. Do you have a post in both accounts? So then it was just a reversal. I need to take a look at what's happened there. I have no idea.  
Just say we're investigating that payment that we were tagged in, unable to fix at the moment.

Maria Pabalan** stopped transcription
