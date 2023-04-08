$(document).ready(function() {
  set_checkbox()
  var columns = get_column()
  generateDataTable(columns, [])
} );

function set_checkbox() {
  var container = document.getElementById('column-container')
      checkboxes = container.querySelectorAll('input[type="checkbox"]'),
      selectall = document.getElementById('check-toggle');

  for (var i = 0; i < checkboxes.length; i++) {
      checkboxes[i].addEventListener('change', function() {
          //Convert to array
          var inputList = Array.prototype.slice.call(checkboxes);
  
          //Set checked  property of selectall input
          selectall.checked = inputList.every(function(c) {
          return c.checked;
          });
      });
  }
  selectall.addEventListener('change', function() {
      for (var i = 0; i < checkboxes.length; i++) {
          checkboxes[i].checked = selectall.checked;
      }
  });
};

function get_column(){
  var selected_columns = []
  var checkbox_container = document.getElementById("column-container")
  var columns = checkbox_container.querySelectorAll('input[type=checkbox]')
  columns.forEach(function(column){
    if(column.checked){
      selected_columns.push(column.value)
    }
  })
  return selected_columns
}

function generateDataTable(columns, search) {
  var table_column = [];
  var default_sort = [];

  for (var i = 0; i < columns.length; i++) {
    // while forming table column, look for creation_date index for default sorting
    if (columns[i] == 'creation_date'){
      default_sort = [i, 'desc']
    }
    table_column.push({
      data: columns[i],
      title: columns[i]
    });
  }

  if ($.fn.DataTable.isDataTable('#dataTable')) {
    $('#dataTable').DataTable().destroy(true);
    $('#holder').append('<table class="table table-bordered" id="dataTable" width="100%" cellspacing="0">')
  }  

  $('#dataTable').DataTable( {
    processing: true,
    serverSide: true,
    searching: false,
    lengthChange: true,
    lengthMenu: [10, 25, 50, 100],
    ajax: {
      url: window.location.href + "data",
      type: 'POST',
      data: {
        'search': search,
        'columns': columns
      }
    },
    columns: table_column,
    order: default_sort
  } );
}

$('#search-button').click(function(event){
  event.preventDefault();
  var search = [];
  var form = document.getElementById("search-form");
  var inputs = form.querySelectorAll('input[type="text"]');

  var start = new Date($("input[name='start']").val());
  var end = new Date($("input[name='end']").val());

  if (!isNaN(start) && !isNaN(end)){
    var options = { day: 'numeric', month: 'numeric', year: 'numeric' };
    var formattedStart = start.toLocaleDateString('en-GB', options);
    var formattedEnd = end.toLocaleDateString('en-GB', options);
    search.push('creation_date=' + formattedStart + ',' + formattedEnd)
  }
  
  inputs.forEach(function(input){
    if (input.value != ""){
      search.push(input.name + '=' + input.value)
    }
  })
  
  var columns = get_column()
  if (columns.length > 0){
    generateDataTable(columns, search)
  }
});

$('#reset-button').click(function() {
  // reset all textboxes
  $('input[type="text"]').val('');
  // reset all date
  $('input[type="date"]').val('');
  // reset all checkboxes
  $('input[type="checkbox"]').prop('checked', true);
});
