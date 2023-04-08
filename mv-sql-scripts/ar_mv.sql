-- ar_invoice_register_mv
drop materialized view ar_invoice_register_mv;
create materialized view ar_invoice_register_mv as
select rcta.trx_number as invoice_number ,
	rcta.trx_date ,
	hp.party_name ,
	hca.account_number ,
	rctta."type" as trx_class,
	rctta."name" as trx_type_name,
	apsa.due_date ,
	apsa.invoice_currency_code ,
	apsa.amount_due_original ,
	apsa.amount_line_items_original ,
	apsa.tax_original ,
	apsa.amount_applied ,
	apsa.amount_due_remaining ,
	apsa.status ,
	rcta.printing_last_printed ,
	rcta.attribute10 as invoice_frequency
from ar.ra_customer_trx_all rcta 
left join ar.ra_cust_trx_types_all rctta on rctta.cust_trx_type_id = rcta.cust_trx_type_id 
left join ar.ar_payment_schedules_all apsa on apsa.customer_trx_id = rcta.customer_trx_id 
left join ar.hz_cust_accounts hca on hca.cust_account_id = rcta.bill_to_customer_id 
left join ar.hz_parties hp on hp.party_id = hca.party_id 
order by rcta.creation_date desc 

-- ar_invoice_attachments_mv
drop materialized view ar_invoice_attachments_mv;
create materialized view ar_invoice_attachments_mv as
select rcta.trx_number as invoice_number , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name  
from ar.ra_customer_trx_all rcta 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = rcta.customer_trx_id  
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name = 'RA_CUSTOMER_TRX'
order by creation_date desc, seq_num

-- ar_receipt_register_mv
drop materialized view ar_receipt_register_mv;
create materialized view ar_receipt_register_mv as
SELECT 
	acra.RECEIPT_NUMBER ,
	rcta.trx_number as invoice_number ,
	acra.RECEIPT_DATE ,
	araa.GL_DATE ,
	hp.party_name ,
	hca.account_number ,
	apsa.invoice_currency_code ,
	acra.AMOUNT ,
	apsa.AMOUNT_APPLIED ,
	apsa.AMOUNT_DUE_ORIGINAL
FROM ar.AR_RECEIVABLE_APPLICATIONS_ALL araa 
LEFT JOIN ar.AR_CASH_RECEIPTS_ALL acra ON acra.CASH_RECEIPT_ID = araa.CASH_RECEIPT_ID 
LEFT JOIN ar.AR_PAYMENT_SCHEDULES_ALL apsa ON apsa.PAYMENT_SCHEDULE_ID = araa.APPLIED_PAYMENT_SCHEDULE_ID
LEFT JOIN ar.RA_CUSTOMER_TRX_ALL rcta ON rcta.CUSTOMER_TRX_ID = araa.APPLIED_CUSTOMER_TRX_ID 
LEFT JOIN ar.HZ_CUST_ACCOUNTS hca on hca.CUST_ACCOUNT_ID = rcta.BILL_TO_CUSTOMER_ID  
LEFT JOIN ar.HZ_PARTIES hp on hp.PARTY_ID = hca.PARTY_ID  
JOIN ar.AR_CASH_RECEIPT_HISTORY_ALL acrha ON acrha.CASH_RECEIPT_HISTORY_ID = araa.CASH_RECEIPT_HISTORY_ID AND acrha.CURRENT_RECORD_FLAG = 'Y'
WHERE araa.APPLIED_CUSTOMER_TRX_ID IS NOT NULL
ORDER BY araa.CREATION_DATE DESC

-- ar_receipt_attachments_mv
drop materialized view ar_receipt_attachments_mv;
create materialized view ar_receipt_attachments_mv as
select acra.receipt_number , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name  
from ar.ar_cash_receipts_all acra  
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = acra.cash_receipt_id
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name = 'AR_CASH_RECEIPTS'
order by fad.creation_date desc, fad.seq_num