$(document).ready(function() {
    $('#metaTable').DataTable( {
        ajax: '/meta-table',
        columns: [
            {data: 'table_name'},
            {data: 'column'},
            {data: 'data_type'}
        ],
        pageLength: 25
        } ); 
} );
