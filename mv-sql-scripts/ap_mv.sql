--  ap_po_invoices_mv
-- drop materialized view ap_po_invoices_mv;
-- create materialized view ap_po_invoices_mv as
-- select aia.invoice_num , pha.segment1 as po_number , aia.creation_date , aia.invoice_date , att.description as term_description , aia.terms_date , aia.description , aia.invoice_type_lookup_code , aia.pay_group_lookup_code , aia.vendor_id , as2.vendor_name , aia.vendor_site_id , aia.invoice_currency_code , aia.payment_currency_code , aia.invoice_amount , aia.amount_paid , aia.discount_amount_taken , aia.amount_applicable_to_discount , aia.total_tax_amount , aia.payment_method_code  
-- from ap.ap_invoices_all aia 
-- join ap.ap_suppliers as2 on as2.vendor_id  = aia.vendor_id 
-- join ap.ap_terms_tl att on att.term_id = aia.terms_id 
-- join ap.ap_invoice_distributions_all aida on aida.invoice_id = aia.invoice_id 
-- join po.po_distributions_all pda on pda.po_distribution_id = aida.po_distribution_id 
-- join po.po_headers_all pha on pha.po_header_id = pda.po_header_id 
-- group by aia.invoice_id , aia.invoice_num , pha.segment1 , aia.creation_date , aia.invoice_date , att.description , aia.terms_date , aia.description , aia.invoice_type_lookup_code , aia.pay_group_lookup_code , aia.vendor_id , as2.vendor_name , aia.vendor_site_id , aia.invoice_currency_code , aia.payment_currency_code , aia.invoice_amount , aia.amount_paid , aia.discount_amount_taken , aia.amount_applicable_to_discount , aia.total_tax_amount , aia.payment_method_code
-- order by aia.creation_date desc

-- invoice_attachments_mv
drop materialized view ap_invoice_attachments_mv;
create materialized view ap_invoice_attachments_mv as
select aia.invoice_num , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name  
from ap.ap_invoices_all aia 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = aia.invoice_id 
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name = 'AP_INVOICES'
order by invoice_id desc, seq_num

-- ap_invoices_mv
drop materialized view ap_invoices_mv;
create materialized view ap_invoices_mv as
select aia.invoice_num , po.po_number , expense.report_header_id , aia.invoice_id , aia.creation_date , aia.invoice_date , att.description as term_description , aia.terms_date , aia.description , aia.invoice_type_lookup_code , aia.pay_group_lookup_code , aia.vendor_id , as2.vendor_name , aia.vendor_site_id , aia.invoice_currency_code , aia.payment_currency_code , aia.invoice_amount , aia.amount_paid , aia.discount_amount_taken , aia.amount_applicable_to_discount , aia.total_tax_amount , aia.payment_method_code  
from ap.ap_invoices_all aia 
join ap.ap_suppliers as2 on as2.vendor_id  = aia.vendor_id 
join ap.ap_terms_tl att on att.term_id = aia.terms_id 
left join (
	select aida.invoice_id , pha.segment1 as po_number
	from  ap.ap_invoice_distributions_all aida
	left join po.po_distributions_all pda on pda.po_distribution_id = aida.po_distribution_id 
	join po.po_headers_all pha on pha.po_header_id = pda.po_header_id 
	group by aida.invoice_id, pha.segment1
) as po on po.invoice_id = aia.invoice_id
left join (
	select aerha.report_header_id, aerha.invoice_num
	from ap.ap_expense_report_headers_all aerha
) as expense on  expense.invoice_num = aia.invoice_num 
group by aia.invoice_id , aia.invoice_num , po.po_number , expense.report_header_id, aia.creation_date , aia.invoice_date , att.description , aia.terms_date , aia.description , aia.invoice_type_lookup_code , aia.pay_group_lookup_code , aia.vendor_id , as2.vendor_name , aia.vendor_site_id , aia.invoice_currency_code , aia.payment_currency_code , aia.invoice_amount , aia.amount_paid , aia.discount_amount_taken , aia.amount_applicable_to_discount , aia.total_tax_amount , aia.payment_method_code
order by aia.creation_date desc

-- expense_attachments_mv
drop materialized view ap_expense_attachments_mv;
create materialized view ap_expense_attachments_mv as
select aerha.invoice_num , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name  
from ap.ap_expense_report_headers_all aerha 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = aerha.report_header_id  
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name = 'OIE_HEADER_ATTACHMENTS'
order by creation_date desc, seq_num

-- expense_headers_mv
drop materialized view ap_expense_headers_mv;
create materialized view ap_expense_headers_mv as
select 
    invoice_num , 
    creation_date , 
    total , 
    description , 
    override_approver_name , 
    amt_due_ccard_company , 
    amt_due_employee 
from ap.ap_expense_report_headers_all aerha 
order by aerha.creation_date desc

-- expense_lines_mv
drop materialized view ap_expense_lines_mv;
create materialized view ap_expense_lines_mv as
select 
	aerha.invoice_num ,
	aerla.report_line_id ,
    aerla.item_description , 
    aerla.amount , 
    aerla.submitted_amount ,
    aerla.daily_amount , 
    aerla.receipt_currency_amount ,
    aerla.category_code ,
    aerla.attribute_category ,
    aerla.justification , 
    aerla.start_expense_date , 
    aerla.end_expense_date , 
    aerla.merchant_name 
from ap.ap_expense_report_lines_all aerla 
left join ap.ap_expense_report_headers_all aerha on aerha.report_header_id = aerla.report_header_id 
order by aerla.creation_date desc
