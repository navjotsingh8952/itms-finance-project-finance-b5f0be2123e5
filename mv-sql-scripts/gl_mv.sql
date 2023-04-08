-- gl_journal_mv
drop materialized view gl_journal_mv;
create materialized view gl_journal_mv as
select gcc.segment1 as area , 
	gac.description as area_description , 
	gcc.segment2 as activity , 
	gac2.description as activity_description , 
	gcc.segment3 as account, 
	gac3.description as account_description, 
	gcc.segment4 as sub_account , 
	gcc.segment5 as entity , 
	gec.description as entity_description,
	gjh."NAME" as journal_name,
	gjh.description as journal_description ,
	gjh.je_category as journal_category ,
	gjh.je_source as journal_source ,
	gjl.je_line_num as line_number ,
	gjl.effective_date ,
	gjl.creation_date ,
	gjl.period_name ,
	gjh.currency_code ,
	gjl.accounted_dr ,
	gjl.accounted_cr ,
	gjl.description as line_description	
from gl.gl_je_lines gjl 
left join gl.gl_je_headers gjh ON gjh.je_header_id  = gjl.je_header_id  
left join gl.gl_code_combinations gcc ON gcc.code_combination_id  = gjl.code_combination_id  
left join gl.gl_area_code gac on gac.flex_value = gcc.segment1 
left join gl.gl_activity_code gac2 on gac2.flex_value = gcc.segment2 
left join gl.gl_account_code gac3 on gac3.flex_value = gcc.segment3 
left join gl.gl_entity_code gec on gec.flex_value = gcc.segment5 
order by gjl.creation_date desc nulls last, gjl.je_header_id  , gjl.je_line_num  

-- gl_area_code_v
create or replace view gl_area_code_v as 
SELECT FLEX_VALUE, ffvt.DESCRIPTION  FROM 
APPLSYS.FND_FLEX_VALUES ffv 
LEFT JOIN APPLSYS.FND_FLEX_VALUES_TL ffvt ON ffv.FLEX_VALUE_ID = ffvt.FLEX_VALUE_ID 
WHERE ffv.FLEX_VALUE_SET_ID = '102752'

-- gl_activity_code_v
create or replace view gl_activity_code_v as 
SELECT FLEX_VALUE, ffvt.DESCRIPTION  FROM 
APPLSYS.FND_FLEX_VALUES ffv 
LEFT JOIN APPLSYS.FND_FLEX_VALUES_TL ffvt ON ffv.FLEX_VALUE_ID = ffvt.FLEX_VALUE_ID 
WHERE ffv.FLEX_VALUE_SET_ID = '102753'

-- gl_account_code_v
create or replace view gl_account_code_v as 
SELECT FLEX_VALUE, ffvt.DESCRIPTION  FROM 
APPLSYS.FND_FLEX_VALUES ffv 
LEFT JOIN APPLSYS.FND_FLEX_VALUES_TL ffvt ON ffv.FLEX_VALUE_ID = ffvt.FLEX_VALUE_ID 
WHERE ffv.FLEX_VALUE_SET_ID = '102754'

-- gl_sub_account_code_v
create or replace view gl_sub_account_code_v as 
SELECT FLEX_VALUE, ffv.parent_flex_value_low , ffvt.DESCRIPTION  FROM 
APPLSYS.FND_FLEX_VALUES ffv 
LEFT JOIN APPLSYS.FND_FLEX_VALUES_TL ffvt ON ffv.FLEX_VALUE_ID = ffvt.FLEX_VALUE_ID 
WHERE ffv.FLEX_VALUE_SET_ID = '102757'

-- gl_entity_code_v
create or replace view gl_entity_code_v as 
SELECT FLEX_VALUE, ffvt.DESCRIPTION  FROM 
APPLSYS.FND_FLEX_VALUES ffv 
LEFT JOIN APPLSYS.FND_FLEX_VALUES_TL ffvt ON ffv.FLEX_VALUE_ID = ffvt.FLEX_VALUE_ID 
WHERE ffv.FLEX_VALUE_SET_ID = '102756'
