import React from 'react';
import { render, screen } from '@testing-library/react';
import Layout from './Layout';

test('renders layout with header, main, and footer', () => {
  render(
    <Layout>
      <div>Test Content</div>
    </Layout>
  );

  expect(screen.getByRole('banner')).toBeInTheDocument();
  expect(screen.getByRole('main')).toBeInTheDocument();
  expect(screen.getByRole('contentinfo')).toBeInTheDocument();
  expect(screen.getByText('Test Content')).toBeInTheDocument();
});