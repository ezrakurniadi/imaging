import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import DocumentUpload from './DocumentUpload';

// Mock the fetch API
global.fetch = jest.fn(() =>
  Promise.resolve({
    ok: true,
    json: () => Promise.resolve({ filename: 'test.pdf' }),
  })
);

describe('DocumentUpload', () => {
  beforeEach(() => {
    fetch.mockClear();
  });

  test('renders upload form with file input and upload button', () => {
    render(<DocumentUpload onUpload={jest.fn()} />);

    expect(screen.getByText('Select a document to upload:')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Upload' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Upload' })).toBeDisabled();
  });

  test('enables upload button when file is selected', () => {
    render(<DocumentUpload onUpload={jest.fn()} />);
    
    const fileInput = screen.getByRole('textbox', { hidden: true });
    const uploadButton = screen.getByRole('button', { name: 'Upload' });
    
    fireEvent.change(fileInput, {
      target: { files: [new File(['test'], 'test.pdf', { type: 'application/pdf' })] },
    });
    
    expect(uploadButton).toBeEnabled();
  });

  test('calls onUpload prop when upload is successful', async () => {
    const onUploadMock = jest.fn();
    render(<DocumentUpload onUpload={onUploadMock} />);
    
    const fileInput = screen.getByRole('textbox', { hidden: true });
    const uploadButton = screen.getByRole('button', { name: 'Upload' });
    
    fireEvent.change(fileInput, {
      target: { files: [new File(['test'], 'test.pdf', { type: 'application/pdf' })] },
    });
    
    fireEvent.click(uploadButton);
    
    expect(uploadButton).toBeDisabled();
    expect(uploadButton).toHaveTextContent('Uploading...');
    
    // Wait for the upload to complete
    await screen.findByText('Upload');
    
    expect(onUploadMock).toHaveBeenCalledWith({ filename: 'test.pdf' });
  });
});