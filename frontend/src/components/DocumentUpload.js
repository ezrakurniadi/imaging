import React, { useState } from 'react';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import './DocumentUpload.css';

const schema = yup.object().shape({
  file: yup
    .mixed()
    .required('Please select a file to upload')
    .test('fileType', 'Unsupported file type', (value) => {
      if (!value) return true;
      
      // Handle FileList object
      let file = value;
      if (value instanceof FileList && value.length > 0) {
        file = value[0];
      }
      
      // Check if the file object has the expected properties
      if (!file.type) {
        // Try to infer the type from the file extension
        const fileName = file.name || '';
        const fileExtension = fileName.split('.').pop().toLowerCase();
        
        const extensionToMimeType = {
          'jpg': 'image/jpeg',
          'jpeg': 'image/jpeg',
          'png': 'image/png',
          'pdf': 'application/pdf',
          'doc': 'application/msword',
          'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        };
        
        const inferredType = extensionToMimeType[fileExtension];
        
        if (inferredType) {
          return true;
        }
        
        return false;
      }
      
      const supportedTypes = [
        'application/pdf',
        'application/msword',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'image/jpeg',
        'image/jpg',
        'image/png'
      ];
      
      // Check for exact match first
      if (supportedTypes.includes(file.type)) {
        return true;
      }
      
      // Handle variations in JPEG reporting
      if (file.type && file.type.toLowerCase().includes('jpeg')) {
        return true;
      }
      
      // Handle variations in JPG reporting
      if (file.type && file.type.toLowerCase().includes('jpg')) {
        return true;
      }
      
      return false;
    })
    .test('fileSize', 'File size is too large (max 5MB)', (value) => {
      if (!value) return true;
      
      // Handle FileList object
      let file = value;
      if (value instanceof FileList && value.length > 0) {
        file = value[0];
      }
      
      return file.size <= 5000000; // 5MB in bytes
    })
});

const DocumentUpload = ({ onUpload }) => {
  const [isUploading, setIsUploading] = useState(false);
  const { register, handleSubmit, formState: { errors }, reset, watch } = useForm({
    resolver: yupResolver(schema)
  });

  // Watch the file field to get its value
  const file = watch('file');

  const handleFileChange = (e) => {
    // The file input is already registered with react-hook-form
    // We don't need to manually update anything here
  };

  const onSubmit = async (data) => {
    if (!data.file) {
      alert('Please select a file to upload');
      return;
    }

    setIsUploading(true);

    try {
      // Get the actual file from the input
      let fileToUpload = data.file;
      if (data.file instanceof FileList && data.file.length > 0) {
        fileToUpload = data.file[0];
      }
      
      console.log('File to upload:', fileToUpload);
      console.log('File type:', fileToUpload.type);
      console.log('File size:', fileToUpload.size);
      console.log('File name:', fileToUpload.name);
      
      const formData = new FormData();
      formData.append('file', fileToUpload);
      
      // Log FormData contents
      for (let [key, value] of formData.entries()) {
        console.log(key, value);
      }

      const response = await fetch('http://localhost:8000/api/documents/upload', {
        method: 'POST',
        body: formData,
      });

      if (response.ok) {
        const result = await response.json();
        onUpload(result);
        reset(); // Reset the form after successful upload
      } else {
        alert('Upload failed');
      }
    } catch (error) {
      console.error('Upload error:', error);
      alert('Upload failed');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="document-upload">
      <h2>Upload Document</h2>
      <form onSubmit={handleSubmit(onSubmit)} className="upload-form">
        <label htmlFor="file-upload">
          Select a document to upload:
        </label>
        <input
          id="file-upload"
          type="file"
          onChange={handleFileChange}
          accept=".pdf,.doc,.docx,.jpg,.jpeg,.png"
          aria-describedby="file-upload-help"
          {...register('file')}
        />
        {errors.file && <p className="error">{errors.file.message}</p>}
        <p id="file-upload-help">Supported formats: PDF, DOC, DOCX, JPG, JPEG, PNG (Max size: 5MB)</p>
        <button
          type="submit"
          disabled={isUploading || !file || errors.file}
          aria-busy={isUploading}
        >
          {isUploading ? 'Uploading...' : 'Upload'}
        </button>
      </form>
    </div>
  );
};

export default DocumentUpload;