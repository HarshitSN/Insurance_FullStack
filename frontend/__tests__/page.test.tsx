/**
 * Comprehensive unit tests for Home page component.
 * Tests rendering, images, links, styling, and user interactions.
 */
import { render, screen } from '@testing-library/react';
import Home from '@/app/page';

// Mock next/image
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props: any) => {
    // eslint-disable-next-line @next/next/no-img-element, jsx-a11y/alt-text
    return <img {...props} />;
  },
}));

describe('Home Component', () => {
  describe('Rendering', () => {
    it('should render without crashing', () => {
      const { container } = render(<Home />);
      expect(container).toBeInTheDocument();
    });

    it('should render main container div', () => {
      const { container } = render(<Home />);
      const mainDiv = container.querySelector('div.flex.flex-col.flex-1');
      expect(mainDiv).toBeInTheDocument();
    });

    it('should render main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement).toBeInTheDocument();
    });
  });

  describe('Next.js Logo', () => {
    it('should render Next.js logo image', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo).toBeInTheDocument();
    });

    it('should have correct logo src', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo).toHaveAttribute('src', '/next.svg');
    });

    it('should have correct logo width', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo).toHaveAttribute('width', '100');
    });

    it('should have correct logo height', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo).toHaveAttribute('height', '20');
    });

    it('should have priority loading on logo', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo).toHaveAttribute('priority');
    });

    it('should have dark:invert class on logo', () => {
      render(<Home />);
      const logo = screen.getByAltText('Next.js logo');
      expect(logo.className).toContain('dark:invert');
    });
  });

  describe('Heading Text', () => {
    it('should render main heading', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading).toBeInTheDocument();
    });

    it('should have correct heading text', () => {
      render(<Home />);
      const heading = screen.getByText('To get started, edit the page.tsx file.');
      expect(heading).toBeInTheDocument();
    });

    it('should have heading as h1 element', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading.tagName).toBe('H1');
    });

    it('should have correct heading classes', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading.className).toContain('text-3xl');
      expect(heading.className).toContain('font-semibold');
    });
  });

  describe('Description Paragraph', () => {
    it('should render description paragraph', () => {
      render(<Home />);
      const description = screen.getByText(/Looking for a starting point/);
      expect(description).toBeInTheDocument();
    });

    it('should contain Templates link text', () => {
      render(<Home />);
      expect(screen.getByText('Templates')).toBeInTheDocument();
    });

    it('should contain Learning link text', () => {
      render(<Home />);
      expect(screen.getByText('Learning')).toBeInTheDocument();
    });

    it('should have paragraph with correct styling', () => {
      const { container } = render(<Home />);
      const paragraph = container.querySelector('p.max-w-md');
      expect(paragraph).toBeInTheDocument();
    });
  });

  describe('Templates Link', () => {
    it('should render Templates link', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Templates' });
      expect(link).toBeInTheDocument();
    });

    it('should have correct Templates link href', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Templates' });
      expect(link).toHaveAttribute('href', 'https://vercel.com/templates?framework=next.js&utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app');
    });

    it('should have correct link styling', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Templates' });
      expect(link.className).toContain('font-medium');
    });
  });

  describe('Learning Link', () => {
    it('should render Learning link', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Learning' });
      expect(link).toBeInTheDocument();
    });

    it('should have correct Learning link href', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Learning' });
      expect(link).toHaveAttribute('href', 'https://nextjs.org/learn?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app');
    });

    it('should have correct link styling', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Learning' });
      expect(link.className).toContain('font-medium');
    });
  });

  describe('Deploy Now Button', () => {
    it('should render Deploy Now link', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: /Deploy Now/ });
      expect(link).toBeInTheDocument();
    });

    it('should have correct Deploy link href', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: /Deploy Now/ });
      expect(link).toHaveAttribute('href', 'https://vercel.com/new?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app');
    });

    it('should have target="_blank" attribute', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: /Deploy Now/ });
      expect(link).toHaveAttribute('target', '_blank');
    });

    it('should have rel="noopener noreferrer" attribute', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: /Deploy Now/ });
      expect(link).toHaveAttribute('rel', 'noopener noreferrer');
    });

    it('should contain Vercel logomark image', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toBeInTheDocument();
    });

    it('should have correct Vercel logo dimensions', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toHaveAttribute('width', '16');
      expect(vercelLogo).toHaveAttribute('height', '16');
    });
  });

  describe('Documentation Button', () => {
    it('should render Documentation link', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Documentation' });
      expect(link).toBeInTheDocument();
    });

    it('should have correct Documentation link href', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Documentation' });
      expect(link).toHaveAttribute('href', 'https://nextjs.org/docs?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app');
    });

    it('should have target="_blank" attribute', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Documentation' });
      expect(link).toHaveAttribute('target', '_blank');
    });

    it('should have rel="noopener noreferrer" attribute', () => {
      render(<Home />);
      const link = screen.getByRole('link', { name: 'Documentation' });
      expect(link).toHaveAttribute('rel', 'noopener noreferrer');
    });
  });

  describe('Layout and Structure', () => {
    it('should have correct container classes', () => {
      const { container } = render(<Home />);
      const mainContainer = container.querySelector('div.flex.flex-col.flex-1');
      expect(mainContainer?.className).toContain('items-center');
      expect(mainContainer?.className).toContain('justify-center');
    });

    it('should have main element with correct classes', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('flex');
      expect(mainElement?.className).toContain('flex-1');
      expect(mainElement?.className).toContain('w-full');
    });

    it('should have content div with flex layout', () => {
      const { container } = render(<Home />);
      const contentDiv = container.querySelector('div.flex.flex-col');
      expect(contentDiv).toBeInTheDocument();
    });

    it('should have button container with flex layout', () => {
      const { container } = render(<Home />);
      const buttonContainer = container.querySelector('div.flex.flex-col.gap-4');
      expect(buttonContainer).toBeInTheDocument();
    });
  });

  describe('Responsive Classes', () => {
    it('should have responsive classes on main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('sm:items-start');
    });

    it('should have responsive classes on content div', () => {
      const { container } = render(<Home />);
      const contentDiv = container.querySelector('div.flex.flex-col.items-center');
      expect(contentDiv?.className).toContain('sm:items-start');
      expect(contentDiv?.className).toContain('sm:text-left');
    });

    it('should have responsive classes on button container', () => {
      const { container } = render(<Home />);
      const buttonContainer = container.querySelector('div.flex.flex-col.gap-4');
      expect(buttonContainer?.className).toContain('sm:flex-row');
    });
  });

  describe('Color Schemes', () => {
    it('should have dark mode classes on container', () => {
      const { container } = render(<Home />);
      const mainContainer = container.querySelector('div.bg-zinc-50');
      expect(mainContainer?.className).toContain('dark:bg-black');
    });

    it('should have dark mode classes on main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('dark:bg-black');
    });

    it('should have dark mode classes on heading', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading.className).toContain('dark:text-zinc-50');
    });
  });

  describe('Images', () => {
    it('should render exactly 2 images', () => {
      render(<Home />);
      const images = screen.getAllByRole('img');
      expect(images).toHaveLength(2);
    });

    it('should have all images with alt text', () => {
      render(<Home />);
      const images = screen.getAllByRole('img');
      images.forEach(img => {
        expect(img).toHaveAttribute('alt');
        expect(img.getAttribute('alt')).not.toBe('');
      });
    });

    it('should have images with correct sources', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      const vercelLogo = screen.getByAltText('Vercel logomark');

      expect(nextLogo).toHaveAttribute('src', '/next.svg');
      expect(vercelLogo).toHaveAttribute('src', '/vercel.svg');
    });
  });

  describe('Links Count and Validation', () => {
    it('should render exactly 4 links', () => {
      render(<Home />);
      const links = screen.getAllByRole('link');
      expect(links).toHaveLength(4);
    });

    it('should have all external links with security attributes', () => {
      render(<Home />);
      const externalLinks = [
        screen.getByRole('link', { name: /Deploy Now/ }),
        screen.getByRole('link', { name: 'Documentation' }),
      ];

      externalLinks.forEach(link => {
        expect(link).toHaveAttribute('target', '_blank');
        expect(link).toHaveAttribute('rel', 'noopener noreferrer');
      });
    });

    it('should have all links with valid href attributes', () => {
      render(<Home />);
      const links = screen.getAllByRole('link');

      links.forEach(link => {
        const href = link.getAttribute('href');
        expect(href).toBeTruthy();
        expect(href).toMatch(/^https?:\/\//);
      });
    });
  });

  describe('Accessibility', () => {
    it('should have proper heading hierarchy', () => {
      render(<Home />);
      const h1 = screen.getByRole('heading', { level: 1 });
      expect(h1).toBeInTheDocument();
    });

    it('should have descriptive link text', () => {
      render(<Home />);

      const templates = screen.getByRole('link', { name: 'Templates' });
      const learning = screen.getByRole('link', { name: 'Learning' });
      const documentation = screen.getByRole('link', { name: 'Documentation' });

      expect(templates).toHaveTextContent('Templates');
      expect(learning).toHaveTextContent('Learning');
      expect(documentation).toHaveTextContent('Documentation');
    });

    it('should have all images with meaningful alt text', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      const vercelLogo = screen.getByAltText('Vercel logomark');

      expect(nextLogo.getAttribute('alt')).toBe('Next.js logo');
      expect(vercelLogo.getAttribute('alt')).toBe('Vercel logomark');
    });
  });

  describe('Boundary Values', () => {
    it('should render with all text content present', () => {
      render(<Home />);
      const container = document.body;
      expect(container.textContent).toBeTruthy();
      expect(container.textContent?.length).toBeGreaterThan(0);
    });

    it('should have non-empty main content', () => {
      const { container } = render(<Home />);
      const main = container.querySelector('main');
      expect(main?.textContent).toBeTruthy();
      expect(main?.textContent?.length).toBeGreaterThan(50);
    });
  });

  describe('Component Structure', () => {
    it('should be a default export function', () => {
      expect(typeof Home).toBe('function');
    });

    it('should return valid JSX', () => {
      const result = render(<Home />);
      expect(result.container.firstChild).toBeTruthy();
    });

    it('should have consistent structure on multiple renders', () => {
      const { container: container1 } = render(<Home />);
      const { container: container2 } = render(<Home />);

      expect(container1.innerHTML).toBe(container2.innerHTML);
    });
  });

  describe('CSS Classes Completeness', () => {
    it('should have all Tailwind utility classes applied', () => {
      const { container } = render(<Home />);
      const allElements = container.querySelectorAll('*');

      // Check that elements with classes exist
      const elementsWithClasses = Array.from(allElements).filter(
        el => el.className && el.className.length > 0
      );

      expect(elementsWithClasses.length).toBeGreaterThan(0);
    });

    it('should have max-width constraints on content', () => {
      const { container } = render(<Home />);
      const maxWidthElements = container.querySelectorAll('[class*="max-w"]');
      expect(maxWidthElements.length).toBeGreaterThan(0);
    });

    it('should have gap spacing in layouts', () => {
      const { container } = render(<Home />);
      const gapElements = container.querySelectorAll('[class*="gap-"]');
      expect(gapElements.length).toBeGreaterThan(0);
    });
  });

  describe('Button Styles', () => {
    it('should have Deploy button with correct background', () => {
      const { container } = render(<Home />);
      const deployButton = screen.getByRole('link', { name: /Deploy Now/ });
      expect(deployButton.className).toContain('bg-foreground');
    });

    it('should have Deploy button with rounded corners', () => {
      render(<Home />);
      const deployButton = screen.getByRole('link', { name: /Deploy Now/ });
      expect(deployButton.className).toContain('rounded-full');
    });

    it('should have Documentation button with border', () => {
      render(<Home />);
      const docButton = screen.getByRole('link', { name: 'Documentation' });
      expect(docButton.className).toContain('border');
    });

    it('should have buttons with hover effects', () => {
      render(<Home />);
      const deployButton = screen.getByRole('link', { name: /Deploy Now/ });
      expect(deployButton.className).toMatch(/hover:/);
    });
  });
});
