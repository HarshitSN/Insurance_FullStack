/**
 * Comprehensive unit tests for RootLayout component.
 * Tests rendering, props, metadata, and font configuration.
 */
import { render, screen } from '@testing-library/react';
import RootLayout, { metadata } from '@/app/layout';

describe('RootLayout Component', () => {
  describe('Rendering', () => {
    it('should render without crashing', () => {
      const { container } = render(
        <RootLayout>
          <div>Test Content</div>
        </RootLayout>
      );
      expect(container).toBeInTheDocument();
    });

    it('should render children prop correctly', () => {
      render(
        <RootLayout>
          <div data-testid="test-child">Child Content</div>
        </RootLayout>
      );
      expect(screen.getByTestId('test-child')).toBeInTheDocument();
      expect(screen.getByText('Child Content')).toBeInTheDocument();
    });

    it('should render html element', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const htmlElement = container.querySelector('html');
      expect(htmlElement).toBeInTheDocument();
    });

    it('should render body element', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const bodyElement = container.querySelector('body');
      expect(bodyElement).toBeInTheDocument();
    });
  });

  describe('HTML Attributes', () => {
    it('should have lang attribute set to "en"', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const htmlElement = container.querySelector('html');
      expect(htmlElement).toHaveAttribute('lang', 'en');
    });

    it('should have className containing font variables on html', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const htmlElement = container.querySelector('html');
      const className = htmlElement?.getAttribute('class') || '';

      expect(className).toContain('--font-geist-sans');
      expect(className).toContain('--font-geist-mono');
    });

    it('should have h-full class on html element', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const htmlElement = container.querySelector('html');
      expect(htmlElement?.className).toContain('h-full');
    });

    it('should have antialiased class on html element', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const htmlElement = container.querySelector('html');
      expect(htmlElement?.className).toContain('antialiased');
    });
  });

  describe('Body Attributes', () => {
    it('should have min-h-full class on body', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const bodyElement = container.querySelector('body');
      expect(bodyElement?.className).toContain('min-h-full');
    });

    it('should have flex class on body', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const bodyElement = container.querySelector('body');
      expect(bodyElement?.className).toContain('flex');
    });

    it('should have flex-col class on body', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );
      const bodyElement = container.querySelector('body');
      expect(bodyElement?.className).toContain('flex-col');
    });
  });

  describe('Children Rendering', () => {
    it('should render multiple children', () => {
      render(
        <RootLayout>
          <div data-testid="child-1">First Child</div>
          <div data-testid="child-2">Second Child</div>
        </RootLayout>
      );
      expect(screen.getByTestId('child-1')).toBeInTheDocument();
      expect(screen.getByTestId('child-2')).toBeInTheDocument();
    });

    it('should render complex nested children', () => {
      render(
        <RootLayout>
          <div>
            <header>Header</header>
            <main>Main Content</main>
            <footer>Footer</footer>
          </div>
        </RootLayout>
      );
      expect(screen.getByText('Header')).toBeInTheDocument();
      expect(screen.getByText('Main Content')).toBeInTheDocument();
      expect(screen.getByText('Footer')).toBeInTheDocument();
    });

    it('should render empty children without crashing', () => {
      const { container } = render(
        <RootLayout>
          <></>
        </RootLayout>
      );
      expect(container).toBeInTheDocument();
    });

    it('should render text node as children', () => {
      render(
        <RootLayout>
          Plain text content
        </RootLayout>
      );
      expect(screen.getByText('Plain text content')).toBeInTheDocument();
    });
  });

  describe('Boundary Values', () => {
    it('should handle very long text content in children', () => {
      const longText = 'A'.repeat(1000);
      render(
        <RootLayout>
          <div>{longText}</div>
        </RootLayout>
      );
      expect(screen.getByText(longText)).toBeInTheDocument();
    });

    it('should handle children with special characters', () => {
      const specialText = '!@#$%^&*()_+-=[]{}|;:\'",.<>?/~`';
      render(
        <RootLayout>
          <div>{specialText}</div>
        </RootLayout>
      );
      expect(screen.getByText(specialText)).toBeInTheDocument();
    });

    it('should handle children with unicode characters', () => {
      const unicodeText = '你好世界 مرحبا 🌍🚀';
      render(
        <RootLayout>
          <div>{unicodeText}</div>
        </RootLayout>
      );
      expect(screen.getByText(unicodeText)).toBeInTheDocument();
    });
  });

  describe('Structure and Hierarchy', () => {
    it('should have correct DOM hierarchy', () => {
      const { container } = render(
        <RootLayout>
          <div data-testid="content">Test</div>
        </RootLayout>
      );

      const html = container.querySelector('html');
      const body = html?.querySelector('body');
      const content = body?.querySelector('[data-testid="content"]');

      expect(html).toBeInTheDocument();
      expect(body).toBeInTheDocument();
      expect(content).toBeInTheDocument();
    });

    it('should render body as direct child of html', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const html = container.querySelector('html');
      const body = html?.querySelector('body');

      expect(body?.parentElement).toBe(html);
    });

    it('should render children inside body', () => {
      const { container } = render(
        <RootLayout>
          <div data-testid="child-content">Child</div>
        </RootLayout>
      );

      const body = container.querySelector('body');
      const child = screen.getByTestId('child-content');

      expect(body).toContainElement(child);
    });
  });

  describe('Props Validation', () => {
    it('should accept readonly children prop', () => {
      const TestComponent = () => (
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const { container } = render(<TestComponent />);
      expect(container).toBeInTheDocument();
    });

    it('should work with React fragments as children', () => {
      render(
        <RootLayout>
          <>
            <div>First</div>
            <div>Second</div>
          </>
        </RootLayout>
      );
      expect(screen.getByText('First')).toBeInTheDocument();
      expect(screen.getByText('Second')).toBeInTheDocument();
    });
  });

  describe('Component Rerendering', () => {
    it('should update when children change', () => {
      const { rerender } = render(
        <RootLayout>
          <div>Initial Content</div>
        </RootLayout>
      );

      expect(screen.getByText('Initial Content')).toBeInTheDocument();

      rerender(
        <RootLayout>
          <div>Updated Content</div>
        </RootLayout>
      );

      expect(screen.getByText('Updated Content')).toBeInTheDocument();
      expect(screen.queryByText('Initial Content')).not.toBeInTheDocument();
    });

    it('should maintain structure on rerender', () => {
      const { container, rerender } = render(
        <RootLayout>
          <div>Content 1</div>
        </RootLayout>
      );

      const htmlBefore = container.querySelector('html');

      rerender(
        <RootLayout>
          <div>Content 2</div>
        </RootLayout>
      );

      const htmlAfter = container.querySelector('html');
      expect(htmlAfter).toHaveAttribute('lang', 'en');
      expect(htmlAfter?.className).toContain('h-full');
    });
  });
});

describe('Metadata Export', () => {
  describe('Structure', () => {
    it('should export metadata object', () => {
      expect(metadata).toBeDefined();
      expect(typeof metadata).toBe('object');
    });

    it('should have title property', () => {
      expect(metadata).toHaveProperty('title');
    });

    it('should have description property', () => {
      expect(metadata).toHaveProperty('description');
    });
  });

  describe('Values', () => {
    it('should have correct title value', () => {
      expect(metadata.title).toBe('Create Next App');
    });

    it('should have correct description value', () => {
      expect(metadata.description).toBe('Generated by create next app');
    });

    it('should have title as string', () => {
      expect(typeof metadata.title).toBe('string');
    });

    it('should have description as string', () => {
      expect(typeof metadata.description).toBe('string');
    });
  });

  describe('Boundary Values', () => {
    it('should have non-empty title', () => {
      expect(metadata.title).not.toBe('');
      expect(metadata.title.length).toBeGreaterThan(0);
    });

    it('should have non-empty description', () => {
      expect(metadata.description).not.toBe('');
      expect(metadata.description.length).toBeGreaterThan(0);
    });

    it('should have reasonable title length', () => {
      expect(metadata.title.length).toBeLessThan(100);
    });

    it('should have reasonable description length', () => {
      expect(metadata.description.length).toBeLessThan(200);
    });
  });
});

describe('Font Configuration', () => {
  describe('Font Variables', () => {
    it('should apply font variables to html element', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const html = container.querySelector('html');
      const className = html?.getAttribute('class') || '';

      expect(className).toContain('--font-geist-sans');
    });

    it('should apply both sans and mono font variables', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const html = container.querySelector('html');
      const className = html?.getAttribute('class') || '';

      expect(className).toContain('--font-geist-sans');
      expect(className).toContain('--font-geist-mono');
    });
  });

  describe('CSS Classes', () => {
    it('should apply all required CSS classes to html', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const html = container.querySelector('html');
      const classes = html?.className.split(' ') || [];

      expect(classes.length).toBeGreaterThan(0);
      expect(classes).toContain('h-full');
      expect(classes).toContain('antialiased');
    });

    it('should apply all required CSS classes to body', () => {
      const { container } = render(
        <RootLayout>
          <div>Test</div>
        </RootLayout>
      );

      const body = container.querySelector('body');
      const classes = body?.className.split(' ') || [];

      expect(classes).toContain('min-h-full');
      expect(classes).toContain('flex');
      expect(classes).toContain('flex-col');
    });
  });
});
