-- requisition_headers_mv
drop materialized view po_requisition_headers_mv;
create materialized view po_requisition_headers_mv as
select prha.segment1 as requisition_number , pha.segment1 as po_number , prha.requisition_header_id , prha.creation_date , prha.description , prha.authorization_status , prha.note_to_authorizer , prha.type_lookup_code , prha.approved_date 
from po.po_requisition_headers_all prha 
join po.po_requisition_lines_all prla on prla.requisition_header_id = prha.requisition_header_id 
join po.po_line_locations_all plla on plla.line_location_id = prla.line_location_id 
join po.po_headers_all pha on pha.po_header_id = plla.po_header_id 
order by creation_date desc 

-- requisition_lines_mv
drop materialized view po_requisition_lines_mv;
create materialized view po_requisition_lines_mv as
select prha.segment1 as requisition_number , prla.requisition_line_id , prla.line_num , prla.item_description , prla.note_to_agent , prla.suggested_vendor_name , prla.cancel_date , prla.requester_email , prla.amount, prla.order_type_lookup_code , prla.purchase_basis , prla.matching_basis
from po.po_requisition_lines_all prla
join  po.po_requisition_headers_all prha on prha.requisition_header_id = prla.requisition_line_id
order by prla.creation_date desc 

-- requisition_action_history_mv
drop materialized view po_requisition_action_history_mv;
create materialized view po_requisition_action_history_mv as
select prha.segment1 as requisition_number, pah.creation_date , pah.sequence_num , pah.action_code , pah.action_date , pah.employee_id , papf.full_name 
from po.po_action_history pah 
join po.po_requisition_headers_all prha on prha.requisition_header_id = pah.object_id 
join hr.per_all_people_f papf on papf.person_id = pah.employee_id 
where pah.object_type_code = 'REQUISITION'
order by prha.creation_date desc , pah.sequence_num

-- requisition_attachments_mv
drop materialized view po_requisition_attachments_mv;
create materialized view po_requisition_attachments_mv as
select prha.segment1 as requisition_number , prha.requisition_header_id , null as requisition_line_id, fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name 
from po.po_requisition_headers_all prha 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = prha.requisition_header_id
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name = 'REQ_HEADERS'
union
select prha2.segment1 as requisition_number , prla.requisition_header_id  , prla.requisition_line_id , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name  
from po.po_requisition_lines_all prla 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = prla.requisition_line_id
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
join po.po_requisition_headers_all prha2 on prha2.requisition_header_id = prla.requisition_header_id 
where fad.entity_name = 'REQ_LINES'
order by requisition_header_id desc, requisition_line_id, seq_num

-- po_headers_mv
drop materialized view po_headers_mv;
create materialized view po_headers_mv as
select pha.segment1 as po_number , pha.creation_date , pha.vendor_id , as2.vendor_name , pha.currency_code , pha.rate_date , pha.authorization_status , pha.approved_date , pha."comments", pha.closed_code , pha.closed_date 
from po.po_headers_all pha 
join ap.ap_suppliers as2 on as2.vendor_id = pha.vendor_id 
order by creation_date desc 

-- po_lines_mv
drop materialized view po_lines_mv;
create materialized view po_lines_mv as
select pha.segment1 as po_number, pla.po_line_id , pla.creation_date , pla.line_num , pla.item_description , plla.amount , plla.amount_received , plla.amount_billed , pla.closed_code , pla.closed_date , pla.closed_reason 
from po.po_lines_all pla 
join po.po_headers_all pha on pha.po_header_id = pla.po_header_id 
join po.po_line_locations_all plla on plla.po_line_id = pla.po_line_id 
order by creation_date desc, pla.line_num 

-- po_action_history_mv
drop materialized view po_action_history_mv;
create materialized view po_action_history_mv as
select pha.segment1 as po_number, pah.creation_date , pah.sequence_num , pah.action_code , pah.action_date , pah.employee_id , papf.full_name 
from po.po_action_history pah 
join po.po_headers_all pha on pha.po_header_id  = pah.object_id 
join hr.per_all_people_f papf on papf.person_id = pah.employee_id 
where pah.object_type_code = 'PO'
order by pha.creation_date desc , pah.sequence_num

-- po_attachments_mv
drop materialized view po_attachments_mv;
create materialized view po_attachments_mv as
select pha.segment1::numeric as po_number , pha.po_header_id , null as po_line_id, fad.attached_document_id , fad.pk1_value , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name 
from po.po_headers_all pha 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = pha.po_header_id
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
where fad.entity_name IN ('PO_HEAD', 'PO_HEADERS')
union 
select pha2.segment1::numeric as po_number , pla.po_header_id , pla.po_line_id ,fad.attached_document_id ,fad.pk1_value , fad.entity_name , fad.seq_num , fad.creation_date , fd.media_id , fl.file_content_type , fl.file_name 
from po.po_lines_all pla 
join applsys.fnd_attached_documents fad on fad.pk1_value::numeric = pla.po_line_id
join applsys.fnd_documents fd on fd.document_id = fad.document_id 
join applsys.fnd_lobs fl on fl.file_id = fd.media_id 
join po.po_headers_all pha2 on pha2.po_header_id = pla.po_header_id 
where fad.entity_name = 'PO_LINES'
order by po_number desc, po_line_id desc, seq_num
