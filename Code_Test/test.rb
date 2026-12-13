require 'sinatra'
require 'fileutils'

set :bind, '0.0.0.0'
set :port, 4567

# ثغرة XSS
get '/' do
  user = params['user'] || 'Guest'
  "<h1>Welcome, #{user}</h1>"
end

# ثغرة Command Injection
post '/execute' do
  command = params['command']
  result = `#{command}` # خطير جدًا لأنه ينفذ الأوامر مباشرة
  "Command Output:\n<pre>#{result}</pre>"
end

# ثغرة Directory Traversal
get '/read_file' do
  file_path = params['file_path']
  if file_path
    begin
      content = File.read(file_path)
      "<pre>#{content}</pre>"
    rescue Errno::ENOENT
      "File not found"
    end
  else
    "No file path provided"
  end
end

# ثغرة لرفع الملفات بدون فلترة
post '/upload' do
  if params['file']
    filename = params['file'][:filename]
    tempfile = params['file'][:tempfile]

    # يتم الحفظ مباشرة بدون أي تحقق
    FileUtils.copy(tempfile.path, "./uploads/#{filename}")
    "File uploaded successfully to ./uploads/#{filename}"
  else
    "No file uploaded"
  end
end

# ثغرة لضعف التهيئة
get '/debug' do
  eval(params['code']) # يسمح بتنفيذ أي كود Ruby يتم إدخاله
end

run!
